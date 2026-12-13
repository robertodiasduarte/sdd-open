// Apoio dos testes: roda o diagnóstico da Vercel sobre as fixtures fictícias do time-exemplo, sem CLI e sem rede.
import { cp, mkdtemp, readFile, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { criarExecutorFixture } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/executor.mjs';
import { executarDiagnostico, carregarCatalogo } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/diagnostico.mjs';

export const AQUI = dirname(fileURLToPath(import.meta.url));
export const RAIZ_SKILL = join(AQUI, '..', '..', '.agents', 'skills', 'sdd-seguranca-plataforma');
export const FIXTURES = join(AQUI, 'fixtures');
export const FIXTURES_VERCEL = join(FIXTURES, 'time-exemplo');
export const SCOPE = 'time-exemplo';
export const TEAM_ID = 'team_EXEMPLO0001';
export const DATA = '2026-12-12';
export const PROJETOS = ['app-interno', 'portal-cliente', 'site-publico'];
export const ARQUIVO_RESPOSTAS = join(FIXTURES_VERCEL, 'respostas-app-interno.json');
export const RESPOSTAS_APP_INTERNO = JSON.parse(await readFile(ARQUIVO_RESPOSTAS, 'utf8'));

// Tipo e respostas de cada projeto no gabarito; o teste pode trocar qualquer um deles nas opções.
export const ENTRADA_DO_GABARITO = Object.freeze({
  'app-interno': { tipo: 'interno', respostas: RESPOSTAS_APP_INTERNO },
  'portal-cliente': { tipo: 'cliente', respostas: {} },
  'site-publico': { tipo: 'publico', respostas: {} },
});

export async function diagnosticar(pasta, projeto, opcoes = {}) {
  const executor = opcoes.executor ?? criarExecutorFixture(pasta);
  const catalogo = opcoes.catalogo ?? await carregarCatalogo();
  const entrada = { tipo: 'cliente', respostas: {}, ...ENTRADA_DO_GABARITO[projeto], scope: SCOPE, projeto, data: DATA, ...opcoes };
  delete entrada.executor;
  delete entrada.catalogo;
  const r = await executarDiagnostico(entrada, { executor, catalogo });
  return { ...r, executor, catalogo };
}

export async function diagnosticarProjeto(projeto, opcoes) {
  return diagnosticar(await copiarFixture(projeto), projeto, opcoes);
}

// Cópia descartável de um projeto. alterar: { arquivo: objeto | (atual) => objeto }.
export async function copiarFixture(projeto, alterar = {}) {
  const pasta = await mkdtemp(join(tmpdir(), 'seg-plat-'));
  await cp(join(FIXTURES_VERCEL, projeto), pasta, { recursive: true });
  for (const [arquivo, mudar] of Object.entries(alterar)) {
    const caminho = join(pasta, `${arquivo}.json`);
    let atual = null;
    try { atual = JSON.parse(await readFile(caminho, 'utf8')); } catch { /* arquivo novo */ }
    const novo = typeof mudar === 'function' ? mudar(atual) : mudar;
    await writeFile(caminho, JSON.stringify(novo));
  }
  return pasta;
}

// Muda o plano do time na cópia (o time-exemplo está no Pro).
export const comPlano = (plano) => (t) => ({ teams: t.teams.map((x) => ({ ...x, plan: plano })) });

export function rodarCli(args, env = process.env) {
  const r = spawnSync(process.execPath, [join(RAIZ_SKILL, 'scripts', 'diagnostico.mjs'), ...args], { encoding: 'utf8', env });
  return { codigo: r.status, stdout: r.stdout, stderr: r.stderr };
}

export const item = (relatorio, id) => relatorio.itens.find((i) => i.id === id);
