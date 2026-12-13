#!/usr/bin/env node
// Diagnóstico da Nota de segurança da plataforma (Vercel e Cloudflare). Só lê a conta; nunca altera nada.
// Uso: node scripts/diagnostico.mjs --tipo cliente --scope <time> --projeto <app> [--respostas r.json]
//      [--anterior relatorio.json] [--saida pasta] [--data AAAA-MM-DD] [--fixture pasta]
//      node scripts/diagnostico.mjs --plataforma cloudflare --tipo cliente --zona <domínio>
//      [--origem gerenciada|propria] [--cabecalhos-no-codigo sim|nao|nao_sei] [--wordpress sim|nao|nao_sei]
//      [--respostas-cloudflare r.json] [--anterior-cloudflare relatorio-cloudflare.json] [--fixture-cloudflare pasta]
//      --plataforma vercel,cloudflare junta os dois (uma nota por plataforma, a menor primeiro)
//      node scripts/diagnostico.mjs --ficha VC-01 | --ficha CF-05
// O token da Cloudflare vem só da variável SEGURANCA_CF_TOKEN (nunca de argumento).
// Saída: 0 ok · 1 parou para não gravar segredo · 2 erro · 3 CLI ou token ausente · 4 token recusado · 64 uso
import { parseArgs } from 'node:util';
import { readFile, writeFile, mkdir, rename, rm, lstat } from 'node:fs/promises';
import { realpathSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { TIPOS_DE_APP, RESPOSTAS_VALIDAS } from './lib/estados.mjs';
import { criarExecutorCli, criarExecutorFixture } from './lib/executor.mjs';
import { lerConta } from './lib/leitura.mjs';
import { avaliarItens } from './lib/avaliacao.mjs';
import { calcularNota } from './lib/nota.mjs';
import { montarRoteiro } from './lib/roteiro.mjs';
import { montarRelatorio, escreverMarkdown, escreverResumo, conferirSemSegredo, SegredoNaSaida, IPV4, IPV6, EMAIL, trocarIPv6, marcarDado, mascararValores } from './lib/relatorio.mjs';
import { escreverMarkdownCombinado, escreverResumoCombinado } from './lib/relatorio-combinado.mjs';
import { criarExecutorApi, criarBuscaDeFixture, conferirDominio } from './lib/cloudflare/api.mjs';
import { conferirToken, PASSOS_TOKEN_AUSENTE, tokenComFormatoValido, dataBr } from './lib/cloudflare/token.mjs';
import { lerZona, lerZonaCloudflare } from './lib/cloudflare/leitura.mjs';
import { REGRAS_CLOUDFLARE } from './lib/cloudflare/regras.mjs';

const AQUI = dirname(fileURLToPath(import.meta.url));
const CATALOGO = join(AQUI, '..', 'references', 'catalogo-vercel.json');
const CATALOGO_CLOUDFLARE = join(AQUI, '..', 'references', 'catalogo-cloudflare.json');
const VARIAVEL_DO_TOKEN = 'SEGURANCA_CF_TOKEN';
const PLATAFORMAS = Object.freeze(['vercel', 'cloudflare']);
const RESPOSTAS_DE_CONTEXTO = Object.freeze(['sim', 'nao', 'nao_sei']);
const NOME_VALIDO = /^[a-z0-9][a-z0-9._-]{0,99}$/;
const DATA_VALIDA = /^\d{4}-\d{2}-\d{2}$/;
const PASTA_PADRAO = 'seguranca-plataforma';

export const SAIDA = Object.freeze({ ok: 0, segredo: 1, erro: 2, semCli: 3, tokenRecusado: 4, uso: 64 });

const PASSOS_SEM_CLI = [
  'Não achei a Vercel CLI pronta neste computador. Faça, um por vez:',
  '1. npm install -g vercel        → termina com "added N packages"',
  '2. vercel --version             → mostra "Vercel CLI" e o número',
  '3. vercel login                 → o navegador abre; confirme; o terminal diz que você entrou',
  '4. vercel whoami                → mostra o seu usuário',
  'Quando terminar, peça o diagnóstico de novo.',
].join('\n');

function contaNaoConfirmada(scope) {
  return [
    `A Vercel CLI está instalada, mas não consegui confirmar a conta no time "${scope}". Confira, um por vez:`,
    '1. vercel whoami                → mostra o seu usuário; se pedir login, rode vercel login',
    '2. vercel teams ls              → o --scope tem de ser o slug de um time da lista',
    '3. a internet deste computador  → sem rede, a CLI não responde',
    'Quando terminar, peça o diagnóstico de novo.',
  ].join('\n');
}

// Data de verdade: 2026-02-29 passa no formato, mas não existe no calendário.
function dataExiste(texto) {
  if (!DATA_VALIDA.test(texto)) return false;
  const [ano, mes, dia] = texto.split('-').map(Number);
  const d = new Date(Date.UTC(ano, mes - 1, dia));
  return d.getUTCFullYear() === ano && d.getUTCMonth() === mes - 1 && d.getUTCDate() === dia;
}

function validarAnterior(anterior) {
  if (anterior === null) return null;
  if (typeof anterior !== 'object' || !Array.isArray(anterior.itens)) {
    throw new Error('o relatório anterior não é um relatorio.json desta skill (falta a lista "itens")');
  }
  return anterior;
}

// Grava os dois arquivos ao lado com nome temporário e só então troca. Se algo falhar no meio, volta o par anterior
// (guardado como cópia de segurança): o relatório nunca fica pela metade nem some.
export async function gravarRelatorio(pasta, arquivos, fs = { writeFile, rename, rm, lstat }) {
  const { writeFile: gravar, rename: renomear, rm: apagar, lstat: estado = lstat } = fs;
  // O destino só pode ser um arquivo comum (ou não existir): uma pasta ou um atalho com o nome do relatório é algo
  // do aluno, e o programa nunca o move nem o apaga.
  for (const [nome] of arquivos) {
    const info = await estado(join(pasta, nome)).catch((erro) => { if (erro.code === 'ENOENT') return null; throw erro; });
    if (info && !info.isFile()) throw new Error(`${join(pasta, nome)} já existe e não é um arquivo; escolha outra pasta em --saida`);
  }
  const passos = arquivos.map(([nome]) => ({
    final: join(pasta, nome),
    tmp: join(pasta, `.${nome}.${process.pid}.tmp`),
    copia: join(pasta, `.${nome}.${process.pid}.anterior`),
    guardou: false,
    trocou: false,
  }));
  try {
    for (const [i, [, conteudo]] of arquivos.entries()) await gravar(passos[i].tmp, conteudo);
    for (const p of passos) {
      try { await renomear(p.final, p.copia); p.guardou = true; }
      catch (erro) { if (erro.code !== 'ENOENT') throw erro; }
    }
    for (const p of passos) { await renomear(p.tmp, p.final); p.trocou = true; }
  } catch (erro) {
    for (const p of passos) {
      await apagar(p.tmp, { force: true });
      if (p.trocou) await apagar(p.final, { force: true, recursive: false }).catch(() => {});
      if (p.guardou) await renomear(p.copia, p.final).catch(() => {});
    }
    throw erro;
  }
  await Promise.all(passos.filter((p) => p.guardou).map((p) => apagar(p.copia, { force: true, recursive: false })));
}

export async function carregarCatalogo() {
  return JSON.parse(await readFile(CATALOGO, 'utf8'));
}

export async function carregarCatalogoCloudflare() {
  return JSON.parse(await readFile(CATALOGO_CLOUDFLARE, 'utf8'));
}

function hojeIso() {
  const agora = new Date();
  const doisDigitos = (n) => String(n).padStart(2, '0');
  return `${agora.getFullYear()}-${doisDigitos(agora.getMonth() + 1)}-${doisDigitos(agora.getDate())}`;
}

async function lerJsonOpcional(caminho, rotulo) {
  if (!caminho) return null;
  try { return JSON.parse(await readFile(caminho, 'utf8')); }
  catch (erro) { throw new Error(`não consegui ler ${rotulo} (${caminho}): ${erro.message}`); }
}

function validarRespostas(respostas) {
  for (const [id, r] of Object.entries(respostas ?? {})) {
    if (!RESPOSTAS_VALIDAS.includes(r)) throw new Error(`resposta inválida para ${id}: use ${RESPOSTAS_VALIDAS.join(', ')}`);
  }
  return respostas ?? {};
}

export async function executarDiagnostico({ tipo, scope, projeto, respostas = {}, anterior = null, data = hojeIso() }, { executor, catalogo }) {
  const cli = await executor.ler('versao', {});
  const conta = cli.ok ? await executor.ler('whoami', { scope }) : cli;
  if (!cli.ok) return { codigo: SAIDA.semCli, mensagem: PASSOS_SEM_CLI };
  if (!conta.ok) return { codigo: SAIDA.semCli, mensagem: contaNaoConfirmada(scope) };

  const leitura = await lerConta(executor, { scope, app: projeto });
  const itens = avaliarItens(catalogo, leitura, { tipo, respostas });
  const nota = calcularNota(itens);
  const roteiro = montarRoteiro(itens, catalogo);
  const relatorio = montarRelatorio({
    catalogo, app: projeto, tipo, plano: leitura.estado.plano, itens, nota, roteiro, data,
    comandos: leitura.comandos, recusas: executor.recusas, anterior, valoresDaConta: [...leitura.listaNegra, ...leitura.listaCurta], valoresSensiveis: [...(leitura.sensiveis ?? [])],
    nomesDeVariavel: (leitura.estado.variaveis ?? []).map((v) => v.key),
  });
  const json = JSON.stringify(relatorio, null, 2);
  const markdown = escreverMarkdown(relatorio, catalogo);
  const resumo = escreverResumo(relatorio);
  conferirSemSegredo(`${json}\n${markdown}\n${resumo}`, leitura.listaNegra, [IPV4, EMAIL]);
  conferirSemSegredo([...relatorio.itens.flatMap((i) => i.nomes_da_conta), ...relatorio.recusas.map((r) => r.comando)].join('\n'), [], [IPV6]);
  return { codigo: SAIDA.ok, relatorio, json, markdown, resumo, falhas: leitura.falhas, scopeForaDosTimes: leitura.scopeForaDosTimes };
}

// Contexto do app (Decision 5 da S3): só a declaração explícita tira o item da nota; nao_sei = item vale.
export function montarContexto({ origem, cabecalhosNoCodigo, wordpress }) {
  return [
    origem === 'gerenciada' && 'origem_gerenciada',
    cabecalhosNoCodigo === 'sim' && 'cabecalhos_no_codigo',
    wordpress === 'nao' && 'sem_wordpress',
  ].filter(Boolean);
}

const recusaDoToken = (mensagem) => ({ codigo: SAIDA.tokenRecusado, mensagem: `Não usei o token da Cloudflare: ${mensagem}` });

// Os avisos citam nomes vindos da API: passam pela mesma limpeza da recusa (token, IP e e-mail viram ***).
function linhasDoToken(token, limpar) {
  const validade = token.expira ? `até ${dataBr(token.expira)}` : 'sem validade';
  return [`TOKEN conferido · dono ${token.dono} · ${validade}`, ...token.avisos.map((a) => `AVISO ${limpar(a)}`)];
}

const API_FORA_DO_AR = 'A API da Cloudflare não respondeu agora (rede, limite de chamadas ou erro do lado dela); o token não foi julgado. Rode de novo em alguns minutos.';

export async function executarDiagnosticoCloudflare({ tipo, zona: dominio, respostas = {}, anterior = null, data = hojeIso(), contexto = [] },
  { executor, catalogo, token }) {
  // O que nunca pode sair: o token (cru, escapado em JSON e em minúsculas/maiúsculas, porque nome de DNS volta em
  // minúsculas), e-mails e IPs vistos. Na S1, valor copiado vira ***; aqui só o token é mascarado: IP e e-mail na
  // saída param o programa (Decision 3). A recusa do token também passa pela máscara: ela cita nomes vindos da API.
  const formasDoToken = [...new Set([token, token.toLowerCase(), token.toUpperCase(), JSON.stringify(token).slice(1, -1)])];
  const semDadoDaConta = (texto) => [IPV4, EMAIL].reduce((t, padrao) => t.replace(new RegExp(padrao.source, `${padrao.flags}g`), '***'), trocarIPv6(texto));
  const limpar = (texto) => semDadoDaConta(mascararValores(texto, formasDoToken));
  const recusar = (mensagem) => recusaDoToken(limpar(mensagem));
  const conferido = await conferirToken(executor, { catalogo, tipo });
  if (conferido.passageira) return { codigo: SAIDA.erro, mensagem: API_FORA_DO_AR };
  if (!conferido.ok) return recusar(`${conferido.causa}\n${conferido.conserto}`);

  const lidaZona = await executor.ler('zona', { dominio });
  if (!lidaZona.ok) {
    if (lidaZona.erro === 'http_401' || lidaZona.erro === 'http_403') return recusar(`este token não pode ler a zona ${dominio}.`);
    return { codigo: SAIDA.erro, mensagem: `Não consegui ler a zona ${dominio} (${lidaZona.motivo}). Rode de novo em alguns minutos.` };
  }
  let zona;
  try { zona = lerZona(lidaZona.dados, dominio); }
  catch { return { codigo: SAIDA.erro, mensagem: `A resposta da zona ${dominio} veio num formato que não reconheço. Nada foi gravado.` }; }
  if (!zona) {
    return recusar(`não achei a zona ${dominio} neste token. Use o domínio principal (exemplo.com.br, não app.exemplo.com.br) e, se já usou, confira a zona na política de zona do token.`);
  }

  if (!zona.protegendo) {
    return { codigo: SAIDA.erro, mensagem: `A zona ${dominio} está pausada ou ainda não ativa (situação: ${zona.pausada ? 'pausada' : limpar(zona.status).slice(0, 20) || 'desconhecida'}): a Cloudflare não está protegendo o site, e uma nota agora não valeria. Ative a zona no painel (Visão geral) e rode de novo.` };
  }
  const listaNegra = new Set(formasDoToken);
  const leitura = await lerZonaCloudflare(executor, { zona, dominio, tipo, listaNegra });
  const itens = avaliarItens(catalogo, leitura, { tipo, respostas, regras: REGRAS_CLOUDFLARE, contexto });
  const nota = calcularNota(itens);
  const roteiro = montarRoteiro(itens, catalogo);
  const relatorio = montarRelatorio({
    catalogo, app: dominio, tipo, plano: zona.plano, itens, nota, roteiro, data,
    comandos: leitura.comandos, recusas: executor.recusas, anterior, valoresDaConta: formasDoToken,
  });
  const json = JSON.stringify(relatorio, null, 2);
  const markdown = escreverMarkdown(relatorio, catalogo);
  const resumo = [escreverResumo(relatorio), ...linhasDoToken(conferido, limpar)].join('\n');
  conferirSemSegredo(`${json}\n${markdown}\n${resumo}`, listaNegra, [IPV4, EMAIL]);
  const copiados = [...relatorio.itens.flatMap((i) => i.nomes_da_conta), ...relatorio.recusas.map((r) => r.comando)].join('\n');
  conferirSemSegredo(copiados, [], [IPV6]);
  return { codigo: SAIDA.ok, relatorio, json, markdown, resumo, listaNegra, falhas: leitura.falhas };
}

function imprimirFicha(catalogo, id) {
  const item = [...catalogo.itens, ...catalogo.fora_da_nota].find((i) => i.id === id);
  if (!item) return null;
  if (!item.ficha) return `${item.nome}: ${item.orientacao}`;
  const f = item.ficha;
  return [`${item.nome} (${item.id})`, `O que é: ${f.o_que_e}`, `No escritório: ${f.no_escritorio}`,
    `Ligar quando: ${f.ligar_quando}`, `Custo: ${f.custo}`, `Risco se não fizer: ${f.risco}`,
    `Recomendação: ${f.recomendacao}`, `Onde: ${f.caminho_painel}`, `Como fazer: ${f.como_fazer}`,
    `Como desfazer: ${f.desfazer}`, `Conferido em ${item.conferido_em} · fonte: ${item.fonte}`].join('\n');
}

function lerPlataformas(texto) {
  const lista = String(texto ?? 'vercel').split(',').map((s) => s.trim()).filter(Boolean);
  if (!lista.length || lista.some((p) => !PLATAFORMAS.includes(p)) || new Set(lista).size !== lista.length) return null;
  return PLATAFORMAS.filter((p) => lista.includes(p));
}

function validarUso(a, plataformas) {
  if (!plataformas) return `--plataforma deve ser ${PLATAFORMAS.join(', ')} ou vercel,cloudflare`;
  if (!TIPOS_DE_APP.includes(a.tipo)) return `--tipo deve ser ${TIPOS_DE_APP.join(', ')}`;
  if (plataformas.includes('vercel') && (!NOME_VALIDO.test(a.scope ?? '') || !NOME_VALIDO.test(a.projeto ?? ''))) {
    return '--scope e --projeto são obrigatórios (letras minúsculas, números, ponto, hífen)';
  }
  if (plataformas.includes('cloudflare')) {
    try { conferirDominio(a.zona); } catch { return '--zona é obrigatória: o domínio da zona, como exemplo.com.br (sem https:// e sem barra)'; }
    if (a.origem && !['gerenciada', 'propria'].includes(a.origem)) return '--origem deve ser gerenciada ou propria';
    for (const [nome, valor] of [['--cabecalhos-no-codigo', a['cabecalhos-no-codigo']], ['--wordpress', a.wordpress]]) {
      if (valor && !RESPOSTAS_DE_CONTEXTO.includes(valor)) return `${nome} deve ser ${RESPOSTAS_DE_CONTEXTO.join(', ')}`;
    }
  }
  if (a.data && !dataExiste(a.data)) return '--data deve ser uma data que existe, no formato AAAA-MM-DD';
  return null;
}

async function rodarVercel(a, dados, catalogo) {
  const executor = a.fixture ? criarExecutorFixture(resolve(a.fixture)) : criarExecutorCli();
  return executarDiagnostico({ tipo: a.tipo, scope: a.scope, projeto: a.projeto, ...dados }, { executor, catalogo });
}

async function rodarCloudflare(a, dados, catalogo) {
  const token = process.env[VARIAVEL_DO_TOKEN] ?? '';
  if (!token.trim()) return { codigo: SAIDA.semCli, mensagem: PASSOS_TOKEN_AUSENTE(VARIAVEL_DO_TOKEN) };
  if (!tokenComFormatoValido(token)) return recusaDoToken(`o valor em ${VARIAVEL_DO_TOKEN} não tem o formato de um token da Cloudflare; guarde de novo só o token, sem aspas nem espaços.`);
  const fetch = a['fixture-cloudflare'] ? criarBuscaDeFixture(resolve(a['fixture-cloudflare'])) : globalThis.fetch;
  const executor = criarExecutorApi({ token, fetch });
  const contexto = montarContexto({ origem: a.origem, cabecalhosNoCodigo: a['cabecalhos-no-codigo'], wordpress: a.wordpress });
  return executarDiagnosticoCloudflare({ tipo: a.tipo, zona: a.zona, ...dados, contexto }, { executor, catalogo, token });
}

async function principal(argv) {
  let a;
  try {
    a = parseArgs({ args: argv, options: {
      tipo: { type: 'string' }, scope: { type: 'string' }, projeto: { type: 'string' }, respostas: { type: 'string' },
      anterior: { type: 'string' }, saida: { type: 'string' }, data: { type: 'string' }, fixture: { type: 'string' },
      ficha: { type: 'string' }, plataforma: { type: 'string' }, zona: { type: 'string' }, origem: { type: 'string' },
      'cabecalhos-no-codigo': { type: 'string' }, wordpress: { type: 'string' }, 'respostas-cloudflare': { type: 'string' },
      'anterior-cloudflare': { type: 'string' }, 'fixture-cloudflare': { type: 'string' },
    } }).values;
  } catch (erro) {
    // A mensagem do parseArgs repete o argumento recebido, que pode ser o token colado por engano: nunca a imprima.
    const opcao = /'(--?[a-z-]+)'/.exec(String(erro.message))?.[1];
    const conhecida = erro.code === 'ERR_PARSE_ARGS_UNKNOWN_OPTION' && opcao && /^--[a-z-]{1,40}$/.test(opcao);
    console.error(conhecida ? `opção desconhecida: ${opcao}. Veja o uso no topo de scripts/diagnostico.mjs.`
      : 'chamada errada: confira as opções no topo de scripts/diagnostico.mjs (o valor recebido não é repetido aqui; o token vai só na variável SEGURANCA_CF_TOKEN).');
    return SAIDA.uso;
  }

  const catalogo = await carregarCatalogo();
  const catalogoCloudflare = await carregarCatalogoCloudflare();
  if (a.ficha) {
    // PLANO, AC-01, AC-04 e AC-06 existem nos dois catálogos: a ficha vem da plataforma pedida. Sem --plataforma,
    // vale a Vercel (como na S1) e, se o id não for dela, a Cloudflare.
    const catalogos = { vercel: catalogo, cloudflare: catalogoCloudflare };
    const pedidas = a.plataforma ? lerPlataformas(a.plataforma) ?? [] : ['vercel'];
    let fichas = pedidas.map((p) => imprimirFicha(catalogos[p], a.ficha)).filter(Boolean);
    if (!fichas.length && !a.plataforma) fichas = [imprimirFicha(catalogoCloudflare, a.ficha)].filter(Boolean);
    const ficha = fichas.length ? fichas.join('\n\n') : null;
    // O que veio em --ficha só é repetido se tiver forma de id (VC-09, CF-14, PLANO): um token colado ali não volta.
    const citado = /^[A-Z]{2,5}(-\d{2})?$/.test(a.ficha) ? `: ${a.ficha}` : ' (use o id do item, como VC-09 ou CF-14)';
    if (!ficha) { console.error(`ficha não encontrada${citado}`); return SAIDA.uso; }
    console.log(ficha);
    return SAIDA.ok;
  }
  const plataformas = lerPlataformas(a.plataforma);
  const erroDeUso = validarUso(a, plataformas);
  if (erroDeUso) { console.error(erroDeUso); return SAIDA.uso; }

  const data = a.data ?? hojeIso();
  let entradas;
  try {
    entradas = {
      vercel: { data, respostas: validarRespostas(await lerJsonOpcional(a.respostas, 'as respostas')),
        anterior: validarAnterior(await lerJsonOpcional(a.anterior, 'o relatório anterior')) },
      cloudflare: { data, respostas: validarRespostas(await lerJsonOpcional(a['respostas-cloudflare'], 'as respostas da Cloudflare')),
        anterior: validarAnterior(await lerJsonOpcional(a['anterior-cloudflare'], 'o relatório anterior da Cloudflare')) },
    };
  } catch (erro) { console.error(erro.message); return SAIDA.uso; }

  const resultados = {};
  try {
    // A Cloudflare primeiro: token ausente ou recusado para tudo antes de qualquer leitura da Vercel.
    if (plataformas.includes('cloudflare')) resultados.cloudflare = await rodarCloudflare(a, entradas.cloudflare, catalogoCloudflare);
    if (resultados.cloudflare && resultados.cloudflare.codigo !== SAIDA.ok) { console.error(resultados.cloudflare.mensagem); return resultados.cloudflare.codigo; }
    if (plataformas.includes('vercel')) resultados.vercel = await rodarVercel(a, entradas.vercel, catalogo);
  } catch (erro) {
    if (erro instanceof SegredoNaSaida) { console.error('Parei para não gravar um segredo no relatório. Nada foi gravado.'); return SAIDA.segredo; }
    console.error(`Erro inesperado no diagnóstico (${erro?.message ?? erro}). Nada foi gravado.`);
    return SAIDA.erro;
  }
  const r = resultados.vercel;
  if (r && r.codigo !== SAIDA.ok) { console.error(r.mensagem); return r.codigo; }

  const pasta = resolve(a.saida ?? PASTA_PADRAO);
  const arquivos = []; let resumo;
  if (r) arquivos.push(['relatorio.json', `${r.json}\n`]);
  const cf = resultados.cloudflare;
  if (cf) arquivos.push(['relatorio-cloudflare.json', `${cf.json}\n`]);
  if (r && cf) {
    const partes = [{ relatorio: r.relatorio, catalogo, resumo: r.resumo }, { relatorio: cf.relatorio, catalogo: catalogoCloudflare, resumo: cf.resumo }];
    const markdown = escreverMarkdownCombinado(partes);
    resumo = escreverResumoCombinado(partes);
    try { conferirSemSegredo(`${markdown}\n${resumo}`, cf.listaNegra); }
    catch { console.error('Parei para não gravar um segredo no relatório. Nada foi gravado.'); return SAIDA.segredo; }
    arquivos.push(['relatorio.md', markdown]);
  } else if (cf) {
    resumo = `PLATAFORMA cloudflare ${marcarDado(cf.relatorio.app)}\n${cf.resumo}`;
    arquivos.push(['relatorio.md', cf.markdown]);
  } else {
    resumo = r.resumo;
    arquivos.push(['relatorio.md', r.markdown]);
  }
  // O relatório diz o que está desligado na conta: fica na máquina, fora do git. O .gitignore com * só vai para a pasta
  // que este programa cria; numa pasta que já existia (--saida . por exemplo) ele tiraria do git o projeto inteiro.
  const pastaNova = await lstat(pasta).then(() => false, () => true);
  await mkdir(pasta, { recursive: true });
  if (pastaNova) await writeFile(join(pasta, '.gitignore'), '*\n', { flag: 'wx' }).catch((e) => { if (e.code !== 'EEXIST') throw e; });
  await gravarRelatorio(pasta, arquivos);
  console.log(resumo);
  if (r?.scopeForaDosTimes) console.log(`AVISO o --scope "${a.scope}" não é o slug de nenhum time da conta; confira com: vercel teams ls`);
  console.log(`RELATORIO ${join(pasta, 'relatorio.md')}`);
  return SAIDA.ok;
}

// Chamado por um caminho com link simbólico, argv[1] e o módulo só coincidem depois de resolvidos os dois.
const real = (caminho) => { try { return realpathSync(caminho); } catch { return resolve(caminho); } };
if (process.argv[1] && real(process.argv[1]) === real(fileURLToPath(import.meta.url))) {
  principal(process.argv.slice(2)).then(
    (codigo) => { process.exitCode = codigo; },
    (erro) => { console.error(`Erro inesperado (${erro?.message ?? erro}). Nada foi gravado.`); process.exitCode = SAIDA.erro; },
  );
}
