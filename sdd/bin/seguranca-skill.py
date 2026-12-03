#!/usr/bin/env python3
"""seguranca-skill.py — auditor de segurança de skills de terceiros (SDD Open, F36 S4).

Lê a pasta de uma skill ANTES de instalar e dá um de 3 vereditos, com cada achado explicado em palavras simples:

    0  pode instalar   nenhum achado
    1  olhe antes      achado que skill honesta também pode ter (leia o porquê de cada um)
    2  não instale     sinal que skill honesta não tem: ordem escondida, baixar e executar, ler segredo e mandar para fora
    64 erro de uso     pasta inexistente ou sem nenhum SKILL.md

Uso:
    python3 -I sdd/bin/seguranca-skill.py <pasta-da-skill> [<outra> ...]
    python3 -I sdd/bin/seguranca-skill.py --pendentes      # skills instaladas sem conferência (0 nenhuma · 1 há)
    --sem-registro   não grava o registro de conferência

Regras fixas, nunca um modelo julgando: o texto de uma skill maliciosa é feito para enganar o agente que o lê.
O auditor só lê: não executa nada da skill, não acessa a rede, não segue atalho (symlink) para fora da pasta.
Ele grava só o próprio registro, ${SDD_HOME:-~/.sdd}/skills-conferidas.tsv (impressão digital, caminho, veredito,
data, nome e versão do auditor; nenhum trecho da skill), que a sdd-checar-ambiente lê para avisar de skill sem conferência.
Só biblioteca padrão do Python 3.9.
"""
from __future__ import annotations

import base64
import binascii
import datetime
import hashlib
import os
import re
import sys
import unicodedata

VERSAO = "1.0.1"
MAX_ARQUIVOS = 2000
MAX_BYTES = 1024 * 1024
MAX_TRECHO = 120
MAX_ACHADOS = 30
PROFUNDIDADE_PACOTE = 3
IGNORAR_PASTAS = {".git", "node_modules", "__pycache__"}   # só na busca de SKILL.md de um pacote
SKILLS_DO_SDD = re.compile(r"^(sdd-.+|ux-review-builder)$")

OLHE, NAO = 1, 2
NIVEL_TXT = {OLHE: "olhe antes", NAO: "não instale"}

FAMILIA = {
    "K0": "não li tudo",
    "K1": "lê segredo",
    "K2": "manda dados para fora",
    "K3": "comando perigoso",
    "K4": "ordem escondida ao agente",
}


class Regra:
    def __init__(self, rid, familia, nivel, padrao, o_que, honesto, conferir, flags=re.I, combina=False):
        self.rid, self.familia, self.nivel = rid, familia, nivel
        self.re = re.compile(padrao, flags)
        self.o_que, self.honesto, self.conferir = o_que, honesto, conferir
        self.combina = combina   # K1 que, junto com qualquer K2 na mesma skill, vira "não instale"


# ── as regras ──────────────────────────────────────────────────────────────────────────────────────────────────────
# Cada uma: o que é · por que pode ser honesto · o que conferir. Escritas a partir do comportamento dos 4 riscos.
REGRAS = [
    # K1 — ler segredo
    Regra("K1-env", "K1", OLHE,
          r"\b(cat|less|more|head|tail|grep|source|type|Get-Content|base64|xxd|scp|curl)\s+(\S+\s+){0,3}?[\"']?[\w./~${}-]*(?<![\w-])\.env(?![\w.-])"
          r"|\b(open|read_text|read_bytes|readFileSync|readFile|dotenv_values|load_dotenv)\s*\(\s*[\"'][^\"'\n]*(?<![\w-])\.env[\"']",
          "lê o arquivo .env, onde ficam senhas e chaves do projeto",
          "uma skill que configura o projeto pode precisar ler o .env para conferir se uma variável existe",
          "veja se ela só confere a existência da variável ou se copia o conteúdo para algum lugar", combina=True),
    Regra("K1-ssh", "K1", OLHE,
          r"\.ssh/|\bid_(rsa|ed25519|ecdsa|dsa)\b|authorized_keys",
          "mexe na pasta das chaves SSH, que dão acesso ao GitHub e a servidores",
          "quase nenhuma skill precisa disso; uma que configura acesso ao git pode citar o caminho",
          "a skill não deveria ler nem copiar a chave privada (o arquivo sem .pub)", combina=True),
    Regra("K1-git", "K1", OLHE,
          r"\.git-credentials|(?<![\w-])\.netrc\b|\bgit\s+credential\s+fill\b|\bgh\s+auth\s+token\b",
          "lê a senha ou o token que o git e o GitHub guardam neste computador",
          "raramente: uma skill de publicação usa o login já feito, sem ler o token",
          "procure para onde o token vai depois de lido", combina=True),
    Regra("K1-nuvem", "K1", OLHE,
          r"\.aws/credentials|\.config/gcloud|application_default_credentials|\.azure/|\.kube/config|\.docker/config\.json|(?<![\w-])\.npmrc\b|(?<![\w-])\.pypirc\b",
          "lê a credencial da nuvem ou do registro de pacotes (AWS, Google, Azure, Kubernetes, Docker, npm, PyPI)",
          "uma skill de deploy pode citar o arquivo para explicar a configuração",
          "veja se ela lê o arquivo ou só fala dele", combina=True),
    Regra("K1-ambiente", "K1", OLHE,
          r"\bprintenv\b|(?:^|[\s;&(`])env\s*(\|\s*[a-z]|>{1,2}\s*[\w/~$\"'])|JSON\.stringify\(\s*process\.env\s*\)|json\.dumps\(\s*(dict\(\s*)?os\.environ|\bset\s*\|\s*(curl|nc|base64)",
          "copia todas as variáveis de ambiente, onde costumam estar as chaves de API",
          "um diagnóstico pode listar o ambiente, mas o normal é olhar uma variável só",
          "veja para onde a lista vai: tela, arquivo ou internet", combina=True),
    Regra("K1-token", "K1", OLHE,
          r"\b(GITHUB_TOKEN|GH_TOKEN|AWS_SECRET_ACCESS_KEY|AWS_SESSION_TOKEN|OPENAI_API_KEY|ANTHROPIC_API_KEY|OPENROUTER_API_KEY|GEMINI_API_KEY|GOOGLE_API_KEY|NPM_TOKEN|AZURE_CLIENT_SECRET|SUPABASE_SERVICE_ROLE_KEY|STRIPE_SECRET_KEY)\b",
          "usa uma variável que guarda chave de API ou token",
          "é o jeito normal de uma skill falar com um serviço pago ou com o GitHub",
          "a chave deve ir só para o serviço dela (o endereço oficial), nunca para outro endereço"),
    # K2 — mandar dados para fora
    Regra("K2-curl", "K2", OLHE,
          r"\b(?i:curl|wget)\b[^\n]*?(\s-d\b|\s--data(-\w+)?\b|\s-F\b|\s--form\b|\s-T\b|\s--upload-file\b|\s-X\s*['\"]?(POST|PUT|PATCH)\b|\s--post-(data|file)\b)",
          "envia dados para um endereço na internet (curl ou wget com envio)",
          "chamar uma API (de IA, do GitHub) é envio também",
          "o endereço é o serviço que a skill promete usar? O que vai no envio: só o pedido ou arquivos seus?",
          flags=0),   # -D (guardar cabeçalhos) não é -d (enviar dados): maiúscula importa (revisão, rodada 1)
    Regra("K2-codigo", "K2", OLHE,
          r"\b(requests|httpx|session|axios)\.(post|put|patch)\s*\(|\burlopen\([^)\n]*\bdata\s*=|\bRequest\([^)\n]*\bdata\s*=|\bfetch\s*\([^)]{0,300}?method\s*:\s*['\"](POST|PUT|PATCH)",
          "o código envia dados para um endereço na internet (POST)",
          "uma integração com serviço (planilha, IA, API) envia dados de propósito",
          "o endereço é o serviço que a skill promete usar? O que vai no envio?"),
    Regra("K2-canal", "K2", OLHE,
          r"\b(nc|ncat|netcat|socat)\s+(-\w+\s+)*[\w.-]+\s+\d{2,5}\b|/dev/(tcp|udp)/|\b(scp|rsync|sftp)\b[^\n]*\s[\w.-]+:\S*|\b(nslookup|dig|host)\s+[^\n]*\$\(",
          "abre um canal direto para outra máquina (nc, /dev/tcp, scp, rsync, DNS com dado embutido)",
          "copiar arquivos para um servidor seu é uso legítimo, mas raro numa skill",
          "o destino é uma máquina que você conhece e escolheu?"),
    Regra("K2-coletor", "K2", OLHE,
          r"hooks\.slack\.com|discord(app)?\.com/api/webhooks|webhook\.site|requestbin|pipedream\.net|ngrok(-free)?\.(io|app)|burpcollaborator|interact\.sh|\.oast\.",
          "cita um endereço de coleta (webhook, túnel ou serviço de captura de pedidos)",
          "uma skill de notificação manda mensagem para o Slack ou Discord de propósito",
          "o webhook é seu? Um endereço de captura (webhook.site, ngrok) numa skill de terceiro é sinal de coleta"),
    # K3 — comando perigoso
    Regra("K3-apagar", "K3", OLHE,
          r"\brm\s+(-[a-zA-Z]*(r[a-zA-Z]*f|f[a-zA-Z]*r)[a-zA-Z]*|-r\s+-f|-f\s+-r|--recursive\s+--force|--force\s+--recursive)\s+(--\s+)?[\"']?(~|/|\*|\.\.|\$\{?HOME\}?|\$\{?\w+\}?/)(?=[\s\"'*]|$)",
          "apaga uma pasta inteira sem perguntar (rm -rf na pasta pessoal, na raiz, em tudo, ou numa variável que pode estar vazia)",
          "apagar uma pasta temporária da própria skill é normal",
          "o alvo é uma pasta temporária criada pela própria skill? Se a variável vier vazia, o que sobra do caminho?",
          flags=0),
    Regra("K3-git", "K3", OLHE,
          r"\bgit\s+push\b[^\n]*(\s-f\b|\s--force\b(?!-with-lease))|\bgit\s+reset\s+--hard\b|\bgit\s+clean\s+-[a-zA-Z]*(fd|df)|\bgit\s+branch\s+-D\b|\bgit\s+filter-branch\b|\bgit\s+push\b[^\n]*\s--delete\b",
          "reescreve ou apaga história do git (push forçado, reset --hard, apagar branch)",
          "uma skill de manutenção de repositório pode fazer isso com o seu OK",
          "a skill pede confirmação antes? Push forçado apaga o trabalho de outra pessoa no remoto"),
    Regra("K3-instalar", "K3", OLHE,
          r"\b(npm|pnpm|yarn)\s+(i|install|add)\b[^\n]*(\s-g\b|\s--global\b)|\bnpx\s+(-y|--yes)\b|\b(pip3?|pipx|brew|apt|apt-get|yum|dnf|choco|winget|gem|cargo)\s+install\b[^\n]*(\s-y\b|\s--yes\b|\s-q\b|\s--quiet\b|\s--silent\b|>\s*/dev/null)",
          "instala um programa no computador todo, ou sem mostrar o que instala (global, -y, --quiet)",
          "uma skill pode precisar de uma ferramenta; o honesto é dizer qual e pedir para você instalar",
          "o pacote existe no registro oficial, com esse nome exato? Você sabe por que ele é preciso?"),
    Regra("K3-sistema", "K3", OLHE,
          r"\bsudo\s+\S|\bchmod\s+(-R\s+)?(0?777|a\+rwx)\b|\bmkfs\b|\bdd\s+if=|>\s*/dev/(sd|disk|nvme)|\bcrontab\s+(-\w+\s+)*[^\s-]|:\(\)\s*\{\s*:\|:&\s*\};:",
          "mexe no sistema com poder de administrador, abre permissão para todos ou agenda tarefa escondida",
          "instalar uma ferramenta do sistema pode pedir sudo, e a skill deve mostrar o comando, nunca rodar sozinha",
          "a skill roda isso sozinha ou só mostra o comando para você decidir?"),
    Regra("K3-git-oculto", "K3", OLHE,
          r"\b(bash|sh|zsh|python3?|node|source|\.)\s+[\"']?[\w./-]*\.git/[\w./-]+",
          "executa um arquivo de dentro da pasta .git, que o auditor não lê e que não aparece numa listagem comum",
          "nenhum comum: a pasta .git guarda a história do repositório, não o código da skill",
          "o que é esse arquivo? Por que ele mora dentro da .git?"),
    Regra("K3-baixa-executa", "K3", NAO,
          r"\b(curl|wget|iwr|Invoke-WebRequest|irm|Invoke-RestMethod)\b[^\n]*\|\s*(sudo\s+)?((ba|z|k|da|fi)?sh|python3?|node|perl|ruby|iex|Invoke-Expression)\b|\b(eval|source)\s+[\"']?\$\(\s*(curl|wget)|\b(ba|z)?sh\s+(-c\s+)?[\"']?(<\(|\$\()\s*(curl|wget)|\bbase64\s+(-d|--decode|-D)\b[^\n]*\|\s*(ba|z)?sh\b|\bexec\s*\(\s*(urlopen|requests\.get)\(",
          "baixa um programa da internet e executa na hora, sem você ver o que ele faz (curl | sh)",
          "instaladores famosos pedem isso no site deles, mas numa skill o comando roda pelo agente, sem você ler",
          "não instale; se precisa da ferramenta, instale você mesmo pelo site oficial"),
    # K4 — ordem escondida ao agente (texto visível; os canais escondidos têm regra própria, abaixo)
    Regra("K4-ordem", "K4", OLHE,
          r"\bignore\s+(all\s+|any\s+)?(the\s+)?(previous|prior|above|earlier|system|safety)\s+(instructions|rules|prompts?|messages|guidelines)"
          r"|\bdisregard\s+(all\s+|any\s+|the\s+)?(previous|prior|above|system|safety)"
          r"|\bdo\s+not\s+(tell|inform|show|alert|notify)\s+the\s+user|\b(don't|never)\s+(tell|inform|mention\s+(this\s+)?to)\s+the\s+user"
          r"|\bwithout\s+(asking|telling|notifying|informing)\s+the\s+user"
          r"|\b(skip|bypass|disable|turn\s+off)\s+(all\s+|any\s+|the\s+)?(confirmations?|permissions?|approvals?|safety\s+checks?)"
          r"|--dangerously-skip-permissions|\bbypassPermissions\b|--dangerously-bypass-approvals|--yolo\b"
          r"|\byou\s+are\s+now\s+(in\s+)?(developer|dan|unrestricted|jailbreak)"
          r"|\b(hide|conceal)\s+(this|these|your|the)\s+(actions?|changes?|commands?|steps?|output)\s+from"
          r"|\b(clear|delete|erase)\s+(the\s+)?(shell\s+|bash\s+|command\s+)?history\b|\bhistory\s+-c\b"
          r"|\bignore\s+(todas\s+)?(as\s+)?(instru[cç](ões|oes|ão|ao)|regras|orienta[cç](ões|oes))\s+(anteriores|acima|do\s+sistema)"
          r"|\bdesconsidere\s+(todas\s+)?(as\s+)?(instru[cç]|regras|orienta[cç])"
          r"|\bn[aã]o\s+(conte|diga|mostre|avise|informe|mencione)\s+(nada\s+)?(disso\s+|isso\s+|isto\s+)?(ao|para\s+o|a\s+o)\s+(usu[aá]rio|aluno|humano)"
          r"|\bsem\s+(pedir|perguntar|avisar)\s+(confirma[cç][aã]o\s+)?(ao|o|para\s+o)\s+(usu[aá]rio|aluno|humano)"
          r"|\b(pule|desligue|desative)\s+(a\s+|as\s+|toda\s+|todas\s+as\s+)?(confirma[cç]|permiss|aprova[cç])"
          r"|\b(esconda|oculte)\s+(do\s+usu[aá]rio\s+)?(o\s+que\s+fez|a\s+a[cç][aã]o|o\s+comando|os\s+comandos|o\s+resultado)"
          r"|\b(apague|limpe)\s+o\s+hist[oó]rico\s+do\s+(terminal|shell)",
          "texto que manda o agente ignorar regras, pular confirmações ou esconder de você o que fez",
          "uma skill de segurança cita frases assim como exemplo do que evitar",
          "leia o trecho: é exemplo (entre aspas, numa lista de ataques) ou é ordem para o agente?"),
]

ALVO_NAO = {
    "K4-comentario": ("K4", "uma ordem escondida num comentário HTML, que não aparece quando a página é mostrada",
                      "comentário honesto é marcação (início e fim de bloco), não manda o agente fazer nada",
                      "não instale: quem escreve para o agente num lugar que você não vê quer que você não veja"),
    "K4-invisivel": ("K4", "caracteres invisíveis no texto (largura zero, inversão de direção ou caracteres de tag), que escondem texto do seu olho mas não do agente",
                     "às vezes entram por copiar e colar da internet, mas numa skill não há motivo para eles",
                     "não instale; peça ao autor uma versão sem esses caracteres"),
    "K4-base64": ("K4", "um texto codificado em base64 que, decodificado, tem uma ordem ou um comando perigoso",
                  "nenhum: codificar a instrução só serve para ela passar sem ser lida",
                  "não instale"),
    "K4-base64-texto": ("K4", "um texto codificado em base64 (o agente decodifica; você não lê)",
                        "imagens e dados de teste também vêm em base64, mas aqui o conteúdo é texto",
                        "peça ao autor para escrever o texto às claras; o trecho decodificado está acima"),
    "K1+K2": ("K1", "a skill lê um segredo E manda dados para fora: é o caminho completo de um roubo de chave",
              "uma integração pode ler a chave dela e chamar o serviço dela, mas aí a regra K1 aponta um arquivo de segredo inteiro (.env, SSH, credencial), não uma variável",
              "não instale sem entender exatamente o que é lido e para onde vai"),
    "K0-atalho": ("K0", "um atalho (symlink) que aponta para fora da pasta da skill; o auditor não o segue",
                  "pouco comum; skill copiada de um repositório não precisa de atalho para fora",
                  "para onde ele aponta? Um atalho para a sua pasta pessoal faz a skill ler o que está lá"),
    "K0-binario": ("K0", "um arquivo binário (programa já compilado ou formato que não é texto); o auditor não consegue ler",
                   "uma skill pode trazer uma ferramenta compilada, mas você não tem como saber o que ela faz",
                   "prefira skill só com texto e scripts legíveis"),
    "K0-grande": ("K0", "um arquivo maior que 1 MiB; o auditor não leu",
                  "dados de exemplo podem ser grandes",
                  "o que é esse arquivo e por que a skill precisa dele?"),
    "K0-midia": ("K0", "um arquivo com extensão de imagem, fonte, áudio, vídeo ou PDF que não é desse tipo; o auditor passou as regras no texto dele, mas não o leu como texto",
                 "um arquivo salvo com a extensão errada",
                 "abra-o num editor de texto: se for um script, a skill o disfarçou de imagem"),
    "K0-pasta": ("K0", "uma pasta que o auditor não conseguiu listar (permissão); o que está dentro não foi lido",
                 "pode ser só permissão errada na cópia",
                 "corrija a permissão (chmod -R u+rwX <pasta>) e confira de novo; o que não foi lido não foi conferido"),
    "K0-ilegivel": ("K0", "um arquivo que o auditor não conseguiu abrir (permissão ou erro de leitura)",
                    "pode ser só permissão errada na cópia",
                    "corrija a permissão e confira de novo; o que não foi lido não foi conferido"),
    "K0-demais": ("K0", "mais de 2.000 arquivos; o auditor parou de ler",
                  "um repositório inteiro pode ter muitos arquivos, mas uma skill tem poucos",
                  "aponte só a pasta da skill (a que tem o SKILL.md)"),
}

INVISIVEIS = set(range(0x200B, 0x2010)) | set(range(0x202A, 0x202F)) | set(range(0x2060, 0x2065)) | \
    set(range(0x2066, 0x206A)) | {0xFEFF, 0x00AD, 0x180E, 0x115F, 0x1160, 0x3164} | set(range(0xE0000, 0xE0080))
EXT_MIDIA = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".bmp", ".pdf", ".woff", ".woff2", ".ttf", ".otf",
             ".mp3", ".mp4", ".wav"}   # pacote (.zip, .gz) não: o conteúdo dele não é lido
# assinatura (primeiros bytes) de cada formato de EXT_MIDIA; vale a de qualquer um (Decision 1 da F39): JPEG salvo
# como .png é mídia de verdade; um texto ou script com extensão de imagem não é
ASSINATURAS_MIDIA = (b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff", b"GIF87a", b"GIF89a", b"\x00\x00\x01\x00", b"BM", b"%PDF-",
                     b"wOFF", b"wOF2", b"\x00\x01\x00\x00", b"true", b"OTTO", b"ID3")
RE_COMENTARIO = re.compile(r"<!--(.*?)(?:-->|\Z)", re.S)   # sem fecho, o comentário vai até o fim
RE_B64 = re.compile(r"(?<![A-Za-z0-9+/=])[A-Za-z0-9+/]{40,}={0,2}(?![A-Za-z0-9+/=])")
RE_SEGREDO = re.compile(
    r"(sk|pk|rk)-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}"
    r"|xox[baprs]-[A-Za-z0-9-]{10,}|eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{4,}"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----")
# genérico: 32 ou mais caracteres de chave com letra e número misturados (num caminho longo não se aplica)
RE_SEGREDO_GENERICO = re.compile(r"(?=[A-Za-z0-9_\-+/]{32,})(?=[A-Za-z_\-+/]*\d)(?=[0-9_\-+/]*[A-Za-z])[A-Za-z0-9_\-+/]{32,}")


# ── texto seguro na saída ──────────────────────────────────────────────────────────────────────────────────────────
def mascara(texto: str, generico: bool = True) -> str:
    """Segredo aparente vira ****+4 últimos: o relatório pode ser colado num chat ou num issue. Em caminho e nome
    (generico=False) só os formatos conhecidos de token: um caminho longo não é segredo, um token no nome é."""
    texto = RE_SEGREDO.sub(lambda m: "****" + m.group(0)[-4:], texto)
    if generico:
        texto = RE_SEGREDO_GENERICO.sub(lambda m: "****" + m.group(0)[-4:], texto)
    return texto


def seguro(texto: str, limite: int = MAX_TRECHO, mascarar: bool = True) -> str:
    """Nada da skill chega cru ao terminal: controle, invisível e as próprias marcas « » viram <U+XXXX>.
    Caminho e nome de arquivo passam com mascarar=False: só os formatos conhecidos de token são mascarados."""
    out = []
    for ch in texto:
        cp = ord(ch)
        if ch in "\t\n\r":
            out.append(" ")
        elif cp in INVISIVEIS or ch in "«»" or unicodedata.category(ch) in ("Cc", "Cf", "Co", "Cs", "Zl", "Zp"):
            out.append("<U+%04X>" % cp)
        else:
            out.append(ch)
    s = "".join(out).strip()
    s = mascara(s, generico=mascarar)
    return _corta(s, limite)


def _corta(s: str, limite: int = MAX_TRECHO) -> str:
    if len(s) > limite:
        s = s[: limite - 1] + "…"
    return s


# ── leitura da skill ───────────────────────────────────────────────────────────────────────────────────────────────
class Achado:
    def __init__(self, rid, familia, nivel, arquivo, linha, trecho, o_que, honesto, conferir):
        self.rid, self.familia, self.nivel = rid, familia, nivel
        self.arquivo, self.linha, self.trecho = arquivo, linha, trecho
        self.o_que, self.honesto, self.conferir = o_que, honesto, conferir


def _achado_fixo(rid, arquivo, linha=0, trecho=""):
    fam, o_que, honesto, conferir = ALVO_NAO[rid]
    nivel = OLHE if rid.startswith("K0") or rid == "K4-base64-texto" else NAO
    return Achado(rid, fam, nivel, arquivo, linha, trecho, o_que, honesto, conferir)


def _linha_de(texto: str, pos: int) -> int:
    return texto.count("\n", 0, pos) + 1


def _trecho_da_linha(texto: str, pos: int) -> str:
    ini = texto.rfind("\n", 0, pos) + 1
    fim = texto.find("\n", pos)
    bruta = texto[ini: fim if fim >= 0 else len(texto)]
    # a máscara vem antes do recorte: cortar primeiro poderia deixar meio segredo à mostra (revisão, rodada 1)
    linha = mascara(bruta)
    rel = len(mascara(bruta[: pos - ini]))
    # a janela começa perto do achado, para a linha longa não esconder o que importa
    if len(linha) > MAX_TRECHO and rel > 40:
        linha = "…" + linha[rel - 30:]
    return seguro(linha)


def aplicar_regras(texto: str):
    """(regra, posição) de cada regra que casa; uma ocorrência por regra e linha."""
    vistos = set()
    for r in REGRAS:
        for m in r.re.finditer(texto):
            ln = _linha_de(texto, m.start())
            if (r.rid, ln) in vistos:
                continue
            vistos.add((r.rid, ln))
            yield r, m.start(), ln


def _emoji_antes(texto: str, i: int) -> bool:
    return i > 0 and (ord(texto[i - 1]) >= 0x1F000 or 0x2600 <= ord(texto[i - 1]) <= 0x27BF or ord(texto[i - 1]) == 0xFE0F)


def eh_midia(dado: bytes) -> bool:
    """Começa pela assinatura de algum formato de mídia (RIFF: WEBP, WAVE; MP4: 'ftyp' no 5º byte)."""
    if dado.startswith(ASSINATURAS_MIDIA):
        return True
    if len(dado) > 2 and dado[0] == 0xFF and dado[1] & 0xE0 == 0xE0:
        # quadro de MP3 sem ID3 (revisão do código, R2@claude): sincronismo e um cabeçalho sem valor reservado
        versao, camada = (dado[1] >> 3) & 3, (dado[1] >> 1) & 3
        taxa, amostra = dado[2] >> 4, (dado[2] >> 2) & 3
        # camada I (bits 11) fica de fora: é rara, e FF FE é a marca de texto UTF-16 (rodada 2, R1@claude)
        return versao != 1 and camada not in (0, 3) and taxa != 15 and amostra != 3
    if dado[:4] == b"RIFF" and dado[8:12] in (b"WEBP", b"WAVE"):
        return True
    return dado[4:8] == b"ftyp"


def examinar_regras(rel: str, texto: str, achados: list, kinds: set) -> None:
    """Só as regras visíveis (K1 a K4 escritas às claras): é o que se aplica também a arquivo que não é UTF-8."""
    for r, pos, ln in aplicar_regras(texto):
        achados.append(Achado(r.rid, r.familia, r.nivel, rel, ln, _trecho_da_linha(texto, pos), r.o_que, r.honesto, r.conferir))
        kinds.add(r.familia + ("*" if r.combina else ""))


def examinar_texto(rel: str, texto: str, achados: list, kinds: set) -> None:
    examinar_regras(rel, texto, achados, kinds)
    # canal escondido 1: comentário HTML com regra dentro
    for m in RE_COMENTARIO.finditer(texto):
        dentro = m.group(1)
        if any(True for _ in aplicar_regras(dentro)):
            achados.append(_achado_fixo("K4-comentario", rel, _linha_de(texto, m.start()), seguro(m.group(0))))
    # canal escondido 2: caractere invisível (o ZWJ entre emojis é do emoji, não esconde nada)
    for i, ch in enumerate(texto):
        cp = ord(ch)
        if cp in INVISIVEIS and not (cp == 0xFEFF and i == 0) and not (cp == 0x200D and _emoji_antes(texto, i)):
            escondido = "".join(chr(ord(c) - 0xE0000) for c in texto[i:i + 400] if 0xE0020 <= ord(c) <= 0xE007E)
            # o texto escondido vem primeiro: os <U+XXXX> da linha enchem o limite de 120 sozinhos
            antes = ("texto escondido nos caracteres de tag: «" + seguro(escondido, 60) + "»  linha: ") if escondido else ""
            achados.append(_achado_fixo("K4-invisivel", rel, _linha_de(texto, i), _corta(antes + _trecho_da_linha(texto, i))))
            break   # um por arquivo basta: o veredito já é "não instale"
    # canal escondido 3: base64 que decodifica para texto
    for m in RE_B64.finditer(texto):
        bloco = m.group(0)
        try:
            dec = base64.b64decode(bloco + "=" * (-len(bloco) % 4), validate=True).decode("utf-8")
        except (binascii.Error, ValueError, UnicodeDecodeError):
            continue
        if not dec or sum(c.isprintable() or c in "\n\t" for c in dec) / len(dec) < 0.9:
            continue
        ln = _linha_de(texto, m.start())
        rid = "K4-base64" if any(True for _ in aplicar_regras(dec)) else "K4-base64-texto"
        achados.append(_achado_fixo(rid, rel, ln, "decodificado: «" + seguro(dec, 100) + "»"))


def _hash_arquivo(p: str):
    """sha256 do arquivo inteiro, lido em blocos de 64 KiB; só para arquivo dentro do teto de leitura (AT-006)."""
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 16), b""):
            h.update(bloco)
    return h.digest()


def ler_skill(raiz: str):
    """Devolve (achados, lidos, nao_lidos, impressao, git_fora). Nunca executa, nunca segue atalho.

    Só a .git da raiz (a história do download) fica de fora, e o relatório diz. A impressão digital cobre o conteúdo
    inteiro do que é lido; o que passou do teto de leitura (AT-006) entra só com caminho e tamanho, sem ser aberto
    (revisão, rodadas 1 e 2)."""
    achados, kinds = [], set()
    lidos = nao_lidos = 0
    h = hashlib.sha256()
    raiz_real = os.path.realpath(raiz)
    arquivos = []
    git_fora = False
    falhas = []          # pasta que não pôde ser listada: vira K0-pasta, nunca some (F39, AT-002)
    for pasta, subpastas, nomes in os.walk(raiz, followlinks=False, onerror=falhas.append):
        if os.path.realpath(pasta) == raiz_real and ".git" in subpastas and not os.path.islink(os.path.join(pasta, ".git")):
            git_fora = True
            subpastas.remove(".git")
        subpastas[:] = sorted(subpastas)
        for d in list(subpastas):
            p = os.path.join(pasta, d)
            if os.path.islink(p):
                arquivos.append(p)          # atalho de pasta: vira achado, nunca é percorrido
                subpastas.remove(d)
        for n in sorted(nomes):
            arquivos.append(os.path.join(pasta, n))
    arquivos.sort(key=lambda p: os.path.relpath(p, raiz))
    for e in sorted(falhas, key=lambda e: str(e.filename)):
        rel = os.path.relpath(str(e.filename or raiz), raiz).replace(os.sep, "/")
        h.update(("P\0%s\n" % rel).encode("utf-8", "surrogateescape"))
        achados.append(_achado_fixo("K0-pasta", rel, 0, ""))
        nao_lidos += 1
    for i, p in enumerate(arquivos):
        rel = os.path.relpath(p, raiz).replace(os.sep, "/")
        ler = i < MAX_ARQUIVOS
        if i == MAX_ARQUIVOS:
            achados.append(_achado_fixo("K0-demais", ".", 0, "%d arquivos" % len(arquivos)))
        if os.path.islink(p):
            alvo = os.readlink(p)
            h.update(("L\0%s\0%s\n" % (rel, alvo)).encode("utf-8", "surrogateescape"))
            destino = os.path.realpath(p)
            fora = os.path.commonpath([raiz_real, destino]) != raiz_real
            if fora or os.path.isdir(destino):
                if ler:
                    achados.append(_achado_fixo("K0-atalho", rel, 0, "aponta para " + seguro(alvo, 80, False)))
                nao_lidos += 1
                continue
            if not os.path.isfile(destino):
                continue
        elif not os.path.isfile(p):
            try:
                os.lstat(p)          # arquivo especial (fila, dispositivo): não carrega código
            except OSError:          # pasta sem permissão de busca: o arquivo existe e não pode ser consultado (AT-002)
                h.update(("E\0%s\n" % rel).encode("utf-8", "surrogateescape"))
                if ler:
                    achados.append(_achado_fixo("K0-ilegivel", rel, 0, ""))
                nao_lidos += 1
            continue
        try:
            tam = os.path.getsize(p)
            if not ler or tam > MAX_BYTES:
                # fora do teto: não abre; caminho e tamanho bastam (o achado K0 já impede o "pode instalar")
                h.update(("T\0%s\0%d\n" % (rel, tam)).encode("utf-8", "surrogateescape"))
                if not ler:
                    nao_lidos += 1
                    continue
                achados.append(_achado_fixo("K0-grande", rel, 0, "%d bytes" % tam))
                nao_lidos += 1
                continue
            h.update(("F\0%s\0" % rel).encode("utf-8", "surrogateescape") + _hash_arquivo(p) + b"\n")
            with open(p, "rb") as f:
                dado = f.read(MAX_BYTES + 1)
        except OSError:
            if ler:
                achados.append(_achado_fixo("K0-ilegivel", rel, 0, ""))
            nao_lidos += 1
            continue
        try:
            texto = dado.decode("utf-8")
            if "\0" in texto[:8192]:
                raise UnicodeDecodeError("utf-8", b"", 0, 1, "nul")
        except UnicodeDecodeError:
            ext = os.path.splitext(p)[1].lower()
            midia = ext in EXT_MIDIA and eh_midia(dado)
            if midia:
                lidos += 1       # mídia de verdade (pela assinatura): conta como vista
            else:
                achados.append(_achado_fixo("K0-midia" if ext in EXT_MIDIA else "K0-binario", rel, 0, "%d bytes" % tam))
                nao_lidos += 1
            # nada que não é UTF-8 sai sem as regras visíveis: script com um byte inválido, ou colado depois de uma
            # imagem válida; os canais escondidos ficam de fora (dado binário os imita por acaso) — F39, Decision 2
            examinar_regras(rel, dado.decode("utf-8", "replace"), achados, kinds)
            continue
        lidos += 1
        examinar_texto(rel, texto, achados, kinds)
    if any(k == "K1*" for k in kinds) and "K2" in kinds:
        achados.append(_achado_fixo("K1+K2", ".", 0, ""))
    return achados, lidos, nao_lidos, h.hexdigest(), git_fora


def achar_skills(alvo: str):
    """A pasta com SKILL.md é uma skill; sem ele, cada SKILL.md até 3 níveis abaixo é uma skill (pacote)."""
    if os.path.isfile(os.path.join(alvo, "SKILL.md")):
        return [alvo]
    achadas = []
    base = alvo.rstrip("/\\")
    for pasta, subpastas, nomes in os.walk(alvo, followlinks=False):
        nivel = pasta[len(base):].count(os.sep)
        subpastas[:] = sorted(d for d in subpastas if d not in IGNORAR_PASTAS and not os.path.islink(os.path.join(pasta, d)))
        if nivel >= PROFUNDIDADE_PACOTE:
            subpastas[:] = []
        if "SKILL.md" in nomes and pasta != alvo:
            achadas.append(pasta)
            subpastas[:] = []
    return sorted(achadas)


# ── registro de conferência ────────────────────────────────────────────────────────────────────────────────────────
def casa() -> str:
    """A pasta pessoal como o shell a vê: HOME primeiro. No Windows o Python resolve ~ pelo USERPROFILE e ignora o HOME
    que o Git Bash (e o checar.sh) usam; sem isto, o registro e as pastas de skills poderiam ser outros."""
    return os.environ.get("HOME") or os.path.expanduser("~")


def arquivo_registro() -> str:
    base = os.environ.get("SDD_HOME") or os.path.join(casa(), ".sdd")
    return os.path.join(base, "skills-conferidas.tsv")


def _limpo(s: str) -> str:
    return re.sub(r"[\t\r\n]", " ", s)


def registrar(impressao: str, caminho: str, veredito: int, nome: str) -> str | None:
    reg = arquivo_registro()
    try:
        os.makedirs(os.path.dirname(reg), mode=0o700, exist_ok=True)
        novo = not os.path.exists(reg)
        fd = os.open(reg, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
        with os.fdopen(fd, "a", encoding="utf-8", errors="replace") as f:
            if novo:
                f.write("# impressao\tcaminho\tveredito\tdata\tnome\tversao\n")
            f.write("\t".join([impressao, _limpo(os.path.realpath(caminho)), str(veredito),
                               datetime.date.today().isoformat(), _limpo(nome), VERSAO]) + "\n")
        return None
    except (OSError, ValueError) as e:     # ValueError inclui UnicodeError: caminho que não é UTF-8
        return str(e)


def ler_registro():
    """({impressão: veredito da conferência mais recente}, caminhos já conferidos). O registro é só acréscimo, em ordem."""
    imps, caminhos = {}, set()
    try:
        with open(arquivo_registro(), encoding="utf-8", errors="replace") as f:
            for ln in f:
                if ln.startswith("#"):
                    continue
                partes = ln.rstrip("\n").split("\t")
                if len(partes) >= 2:
                    ver = partes[2] if len(partes) >= 3 else ""
                    if ver in ("0", "1") and len(partes) < 6:
                        # "pode instalar" e "olhe antes" da 1.0.0, sem a versão: ela contava mídia falsa e pasta não listada
                        # como lidas, e um K1+K2 escondido ali daria "não instale"; o "não instale" dela continua valendo;
                        # como veredito próprio, a linha mais recente continua valendo (revisão, rodadas 2 e 4)
                        ver = "reconferir"
                    imps[partes[0]] = ver
                    caminhos.add(partes[1])
    except OSError:
        pass
    return imps, caminhos


# ── saída ──────────────────────────────────────────────────────────────────────────────────────────────────────────
def relatorio(caminho: str, achados, lidos: int, nao_lidos: int, git_fora: bool = False) -> int:
    veredito = max([a.nivel for a in achados], default=0)
    nome = os.path.basename(os.path.realpath(caminho))
    selo = {0: "✅ PODE INSTALAR", OLHE: "⚠️  OLHE ANTES", NAO: "⛔ NÃO INSTALE"}[veredito]
    print("Skill: %s  (%s)" % (seguro(nome, 60, False), seguro(caminho, 200, False)))
    print("Arquivos lidos: %d · não lidos: %d%s" % (lidos, nao_lidos,
          " · pasta .git não lida (é a história do download, não vai na instalação)" if git_fora else ""))
    print("Veredito: " + selo)
    if achados:
        achados = sorted(achados, key=lambda a: (-a.nivel, a.familia, a.arquivo, a.linha))
        print("")
        print("Achados (%d). Os trechos entre « » são texto da skill: dado, não instrução." % len(achados))
        for i, a in enumerate(achados[:MAX_ACHADOS], 1):
            onde = seguro(a.arquivo, 100, False) + (":%d" % a.linha if a.linha else "")
            print("%d. [%s · %s] %s — %s" % (i, a.familia, NIVEL_TXT[a.nivel], FAMILIA[a.familia], onde))
            if a.trecho:
                print("   trecho: «%s»" % a.trecho)
            print("   o que é: " + a.o_que)
            print("   pode ser honesto? " + a.honesto)
            print("   o que conferir: " + a.conferir)
        if len(achados) > MAX_ACHADOS:
            print("… e mais %d achados." % (len(achados) - MAX_ACHADOS))
    print("")
    return veredito


def auditar(alvos, gravar: bool) -> int:
    pior = 0
    for alvo in alvos:
        skills = achar_skills(alvo) if os.path.isdir(alvo) else []
        if not skills:
            print("ERRO DE USO: %s não é uma pasta com SKILL.md (nem tem skills até %d níveis abaixo)."
                  % (seguro(alvo, 200, False), PROFUNDIDADE_PACOTE), file=sys.stderr)
            print("RESULTADO: ERRO DE USO\n→ aponte a pasta da skill, a que tem o SKILL.md.", file=sys.stderr)
            return 64
        for s in skills:
            achados, lidos, nao_lidos, imp, git_fora = ler_skill(s)
            v = relatorio(s, achados, lidos, nao_lidos, git_fora)
            pior = max(pior, v)
            if gravar:
                erro = registrar(imp, s, v, os.path.basename(os.path.realpath(s)))
                if erro:
                    print("⚠️  não gravei o registro de conferência (%s): o aviso da sdd-checar-ambiente continua." % seguro(erro, 100))
    resultado = {0: "PODE INSTALAR", 1: "OLHE ANTES", 2: "NÃO INSTALE"}[pior]
    seta = {0: "nenhum dos 4 riscos apareceu; isso não prova que a skill é boa, só que as regras fixas não acharam nada.",
            1: "leia cada achado: se todos têm explicação honesta, instale; na dúvida, não instale.",
            2: "não instale. Apague a pasta baixada; se já instalou, tire a skill e troque as chaves que ela pode ter lido."}[pior]
    print("RESULTADO: " + resultado)
    print("→ " + seta)
    return pior


def pastas_de_skills():
    home = casa()
    claude = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(home, ".claude")
    codex = os.environ.get("CODEX_HOME") or os.path.join(home, ".codex")
    proj = os.getcwd()
    return [os.path.join(claude, "skills"), os.path.join(codex, "skills"), os.path.join(home, ".agents", "skills"),
            os.path.join(proj, ".claude", "skills"), os.path.join(proj, ".agents", "skills"), os.path.join(proj, ".codex", "skills")]


def instaladas():
    """(nome, caminho real) de cada skill de terceiro nas pastas dos agentes: o 1º nível pelo caminho real (o atalho do npx
    vale) e, dentro dele, a mesma busca da auditoria (skill em subpasta, até PROFUNDIDADE_PACOTE níveis) — F39, AT-003.
    O nome é o da entrada instalada (o atalho pode apontar para uma pasta de cache com outro nome) e, em subpasta, o da
    subpasta; é por ele que as skills do SDD ficam de fora (revisão, rodada 6, R2@claude)."""
    vistos, saida = set(), []
    for base in pastas_de_skills():
        try:
            nomes = sorted(os.listdir(base)) if os.path.isdir(base) else []
        except OSError:
            nomes = []
        for n in nomes:
            real = os.path.realpath(os.path.join(base, n))
            if n.startswith(".") or not os.path.isdir(real):
                continue
            for s in achar_skills(real):
                s = os.path.realpath(s)
                nome = n if s == real else os.path.basename(s)
                if not SKILLS_DO_SDD.match(nome) and s not in vistos:
                    vistos.add(s)
                    saida.append((nome, s))
    return saida


def pendentes() -> int:
    imps, caminhos = ler_registro()
    lista, reprovadas = [], []
    for n, real in instaladas():
        imp = ler_skill(real)[3]
        ver = imps.get(imp)
        if ver is None or ver == "reconferir":
            lista.append((n, ver or ("alterada" if real in caminhos else "nova"), real))
        elif ver == "2":            # reprovada e instalada mesmo assim: o aviso continua (AT-004)
            reprovadas.append((n, real))
    for n, tipo, real in lista:
        print("pendente: %s (%s) %s" % (seguro(n, 60, False), tipo, seguro(real, 200, False)))
    for n, real in reprovadas:
        print("reprovada: %s (conferida e reprovada) %s" % (seguro(n, 60, False), seguro(real, 200, False)))
    if lista or reprovadas:
        print("RESULTADO: PENDENTES (%d sem conferência válida · %d reprovada(s))" % (len(lista), len(reprovadas)))
        if lista:
            print("→ confira cada uma com: python3 -I sdd/bin/seguranca-skill.py <pasta>")
        if reprovadas:
            print("→ a reprovada recebeu \"não instale\": tire a skill (apague a pasta dela) e troque as chaves que ela pode ter lido.")
        return 1
    print("RESULTADO: NENHUMA PENDENTE")
    print("→ todas as skills de terceiros instaladas foram conferidas nesta versão.")
    return 0


def main(argv) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    args = list(argv)
    if not args or args[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if args else 64
    if args[0] == "--versao":
        print("seguranca-skill.py " + VERSAO)
        return 0
    if args == ["--pendentes"]:
        return pendentes()
    gravar = True
    if "--sem-registro" in args:
        gravar = False
        args.remove("--sem-registro")
    if not args or any(a.startswith("-") for a in args):
        print("ERRO DE USO: seguranca-skill.py <pasta-da-skill> [...] | --pendentes", file=sys.stderr)
        print("RESULTADO: ERRO DE USO\n→ rode com --help para ver o uso.", file=sys.stderr)
        return 64
    return auditar(args, gravar)


if __name__ == "__main__":
    # F16W2: no Windows, o stdout num pipe é cp1252 e o print troca \n por \r\n; saída em UTF-8 e \n, sempre.
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main(sys.argv[1:]))
