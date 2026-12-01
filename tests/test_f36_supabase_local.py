"""F36 S2 — AT-014: o banco visto de fora contra um Supabase local de verdade.

Só roda com SDD_SUPABASE_LOCAL=1, o CLI `supabase` e o Docker no ar (a suíte normal pula, dizendo por quê: subir o
Supabase leva minutos e só existe onde há Docker). Cria um projeto temporário com 4 problemas plantados e 4 casos
certos (tabela protegida, tabela sem RLS e sem linha, função revogada, bucket privado), em portas próprias, lê as chaves de `supabase status -o env` na hora (nunca escritas no repositório), serve uma
página local com `createClient(<api>, <chave pública>)` e confere que o script acha exatamente os 4 problemas.
A saída do script e o relatório nunca trazem uma chave inteira (LM-020).
"""
from __future__ import annotations

import http.server
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, Sandbox

SCRIPT = RAIZ / "sdd/bin/seguranca-app.sh"
CATALOGO = RAIZ / ".agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md"
F = "F99_SUPABASE"
API = 55321               # portas próprias, longe do 54321 de um Supabase local que a pessoa já tenha no ar
MIGRACAO = """
create table public.sdd_lida (id int primary key, nome text);
insert into public.sdd_lida values (1, 'x'), (2, 'y');
alter table public.sdd_lida enable row level security;
create policy ler_todos on public.sdd_lida for select to anon using (true);
create table public.sdd_protegida (id int primary key, nome text);
insert into public.sdd_protegida values (1, 'z');
alter table public.sdd_protegida enable row level security;
create table public.sdd_vazia (id int primary key);
create function public.liberada() returns int language sql stable as $$ select 1 $$;
grant execute on function public.liberada() to anon;
create function public.revogada() returns int language sql stable as $$ select 2 $$;
revoke execute on function public.revogada() from public, anon;
insert into storage.buckets (id, name, public) values ('publico', 'publico', true), ('privado', 'privado', false);
"""
EXCLUIR = "studio,imgproxy,mailpit,realtime,edge-runtime,logflare,vector,supavisor,postgres-meta"


def motivo_para_pular() -> str:
    if os.environ.get("SDD_SUPABASE_LOCAL") != "1":
        return "prova opcional: rode com SDD_SUPABASE_LOCAL=1 (precisa do CLI supabase e do Docker no ar)"
    if not shutil.which("supabase"):
        return "o CLI supabase não está no PATH"
    if not shutil.which("docker") or subprocess.run(["docker", "info"], capture_output=True).returncode != 0:
        return "o Docker não está no ar"
    return ""


def mascara(texto: str, chaves: list[str]) -> str:
    for k in chaves:
        if k:
            texto = texto.replace(k, "…" + k[-4:])
    return texto


@unittest.skipIf(motivo_para_pular(), motivo_para_pular() or "-")
class SupabaseLocal(Sandbox):
    def test_at014_quatro_problemas_plantados_e_quatro_casos_certos(self):
        pasta = Path(tempfile.mkdtemp(prefix="sdd-supabase-"))
        self.addCleanup(shutil.rmtree, pasta, True)
        roda = lambda *a: subprocess.run(["supabase", *a], cwd=pasta, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900)
        self.assertEqual(roda("init", "--force").returncode, 0)
        conf = pasta / "supabase/config.toml"
        texto = conf.read_text(encoding="utf-8")
        texto = re.sub(r'(?m)^project_id = ".*"$', 'project_id = "sdd-f36-s2"', texto)
        for velho, novo in (("54321", str(API)), ("54322", str(API + 1)), ("54323", str(API + 2)),
                            ("54324", str(API + 3)), ("54327", str(API + 6)), ("54329", str(API + 8))):
            texto = texto.replace("port = %s" % velho, "port = %s" % novo)
        conf.write_text(texto, encoding="utf-8")
        (pasta / "supabase/migrations").mkdir(exist_ok=True)
        carimbo = time.strftime("%Y%m%d%H%M%S")      # montado na hora: o publish-gate barra 11+ dígitos seguidos
        (pasta / ("supabase/migrations/%s_plantio.sql" % carimbo)).write_text(MIGRACAO, encoding="utf-8")
        self.addCleanup(roda, "stop", "--no-backup")
        ini = roda("start", "-x", EXCLUIR)
        self.assertEqual(ini.returncode, 0, ini.stderr[-2000:])
        env = dict(re.findall(r'(?m)^([A-Z_0-9]+)="?(.*?)"?$', roda("status", "-o", "env").stdout))
        api, anon = env["API_URL"], env["ANON_KEY"]
        chaves = [env.get(k, "") for k in ("ANON_KEY", "PUBLISHABLE_KEY", "SERVICE_ROLE_KEY", "SECRET_KEY", "JWT_SECRET")]

        site = pasta / "site"
        site.mkdir()
        (site / "index.html").write_text('<html><head><script src="/app.js"></script></head><body>ok</body></html>',
                                         encoding="utf-8")
        (site / "app.js").write_text(
            'const s = createClient("%s", "%s");\ns.from("sdd_lida"); s.from("sdd_protegida"); s.from("sdd_vazia");\n'
            's.storage.from("publico"); s.storage.from("privado");\n' % (api, anon), encoding="utf-8")

        class H(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *a, **k):
                super().__init__(*a, directory=str(site), **k)

            def log_message(self, *a):
                pass

        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.server_close)
        self.addCleanup(srv.shutdown)

        p = self.repo("app")
        self.escreve(p, "sdd/config.yaml", 'security:\n  app_url: "http://127.0.0.1:%d/"\n  app_dominios: "127.0.0.1:%d"\n'
                     % (srv.server_address[1], API))
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", CATALOGO, "--feature", F], p)
        rel = (p / "sdd/reports/evidence" / F / "APP_PUBLICADO.md").read_text(encoding="utf-8")
        saida = out + err
        log = os.environ.get("SDD_SUPABASE_LOCAL_LOG")
        if log:
            Path(log).write_text(mascara("$ supabase start -x %s (projeto temporário, API na porta %d)\n%s\n[exit=%d]\n\n%s"
                                         % (EXCLUIR, API, saida, rc, rel), chaves), encoding="utf-8")
        for k in chaves:
            if k:
                self.assertNotIn(k, saida + rel)
        self.assertEqual(rc, 1, saida)
        for titulo in ("### S01 · A01-tabela", "### S03 · A03-funcao", "### S04 · A04-bucket", "### S08 · A08-cadastro"):
            self.assertEqual(rel.count(titulo), 1, titulo)
        self.assertIn("1 tabela(s) legível(is)", rel)          # a fechada não conta
        self.assertIn("1 função(ões)", rel)                      # a revogada não aparece
        self.assertIn("1 bucket(s) público(s)", rel)             # o privado não conta
        self.assertIn("tabelas conferidas: 3 (vazias ou protegidas: 2) · buckets conferidos: 2", rel)   # a vazia não conta
        self.assertIn("sdd_lida", saida)                           # o nome sai no terminal
        self.assertNotIn("sdd_lida", rel)                         # e não no relatório


class Pulo(unittest.TestCase):
    def test_at014_sem_o_binario_docker_pula_em_vez_de_quebrar(self):
        # revisão S2, R5@codex e R7@claude: docker fora do PATH levantava FileNotFoundError na importação
        from unittest import mock
        acha = lambda nome: "/bin/supabase" if nome == "supabase" else None
        with mock.patch.dict(os.environ, {"SDD_SUPABASE_LOCAL": "1"}), mock.patch.object(shutil, "which", acha):
            self.assertEqual(motivo_para_pular(), "o Docker não está no ar")


if __name__ == "__main__":
    unittest.main()
