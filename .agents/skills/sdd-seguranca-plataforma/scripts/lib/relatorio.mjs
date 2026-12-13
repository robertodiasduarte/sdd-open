// Relatório: JSON de formato fixo, Markdown para o aluno e resumo curto para o agente.
// Texto lido da conta é dado: limpo, curto e sempre entre delimitadores. Nada é gravado se um segredo aparecer.
import { isIPv6 } from 'node:net';
import { ESTADOS, NOME_DO_TIPO, SIMBOLO_DO_NIVEL, DIAS_PARA_REFAZER, rotuloDoEstado } from './estados.mjs';

const TAMANHO_MAXIMO_DE_DADO = 120;
const PADROES_DE_SEGREDO = [/\bsk-[A-Za-z0-9_-]{16,}/, /\bsb_secret_[A-Za-z0-9_-]{8,}/, /\bghp_[A-Za-z0-9]{20,}/,
  /\bvercel_[A-Za-z0-9_-]{20,}/, /\beyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}/];

export class SegredoNaSaida extends Error {}

export const NOME_DA_PLATAFORMA = Object.freeze({ vercel: 'Vercel', cloudflare: 'Cloudflare' });
// Guarda extra do módulo Cloudflare (Decision 3 da S3): IP e e-mail nunca saem, mesmo que algo os tenha copiado.
export const IPV4 = /\b(?:\d{1,3}\.){3}\d{1,3}\b/;
// IPv6 tem formas demais para uma regex só (::1, 2001:db8::, ::ffff:192.0.2.1) e uma regex larga pega hora (12:30:45).
// Por isso cada trecho de hexadecimais, pontos e dois-pontos com 2 ou mais ':' é conferido pelo próprio Node (isIPv6).
const CANDIDATO_IPV6 = /(?<![\w.:])[0-9a-f.:]*:[0-9a-f.:]*(?![\w:])/gi;
const ipv6Valido = (trecho) => (trecho.match(/:/g) ?? []).length >= 2 && isIPv6(trecho.replace(/\.+$/, ''));
export function trocarIPv6(texto, por = '***') {
  return String(texto ?? '').replace(CANDIDATO_IPV6, (t) => (ipv6Valido(t) ? t.replace(/^(.*?)(\.*)$/, `${por}$2`) : t));
}
// Mesmo formato de uma regex para conferirSemSegredo: só o test.
export const IPV6 = Object.freeze({ test: (texto) => (String(texto ?? '').match(CANDIDATO_IPV6) ?? []).some(ipv6Valido) });
export const EMAIL = /[^\s@‹›]+@[^\s@‹›]+\.[a-z]{2,}/i;

export function limparDado(texto) {
  return String(texto ?? '')
    .replace(/[\u0000-\u001f\u007f`‹›|]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .slice(0, TAMANHO_MAXIMO_DE_DADO);
}

const MASCARA = '***';
const TAMANHO_PARA_MASCARAR_DENTRO_DA_PALAVRA = 3;
const escaparRegex = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

// Texto copiado da conta (nome de regra, de variável, comando recusado) pode repetir o valor de uma variável. Valor
// com 3 caracteres ou mais é trocado onde aparecer; valor menor só quando aparece como palavra inteira, para não
// desfigurar todo nome que tenha a mesma letra.
export function mascararValores(texto, valores) {
  let saida = String(texto ?? '');
  for (const valor of [...(valores ?? [])].sort((a, b) => b.length - a.length)) {
    const v = valor.trim();
    if (!v) continue;
    saida = v.length >= TAMANHO_PARA_MASCARAR_DENTRO_DA_PALAVRA
      ? saida.split(v).join(MASCARA)
      : saida.replace(new RegExp(`(?<![\\p{L}\\p{N}])${escaparRegex(v)}(?![\\p{L}\\p{N}])`, 'gu'), MASCARA);
  }
  return saida;
}

export const marcarDado = (texto) => `‹dado›${limparDado(texto)}‹/dado›`;

export function conferirSemSegredo(texto, listaNegra, padroesExtras = []) {
  for (const valor of listaNegra) if (texto.includes(valor)) throw new SegredoNaSaida('valor de segredo na saída');
  for (const padrao of [...PADROES_DE_SEGREDO, ...padroesExtras]) if (padrao.test(texto)) throw new SegredoNaSaida('padrão de segredo na saída');
}

export function somarDias(dataIso, dias) {
  const d = new Date(`${dataIso}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() + dias);
  return d.toISOString().slice(0, 10);
}

const dataBr = (iso) => iso.split('-').reverse().join('/');
export const notaBr = (n) => n.toFixed(1).replace('.', ',');

function compararComAnterior(anterior, atual) {
  if (!anterior) return null;
  const antes = new Map((anterior.itens ?? []).map((i) => [i.id, i.estado]));
  const mudancas = atual.itens.filter((i) => antes.has(i.id) && antes.get(i.id) !== i.estado)
    .map((i) => ({ id: i.id, nome: i.nome, antes: antes.get(i.id), depois: i.estado }));
  const notaAnterior = typeof anterior.nota === 'number' ? anterior.nota : null;
  return { nota_anterior: notaAnterior, delta: notaAnterior === null ? null : Math.round((atual.nota - notaAnterior) * 10) / 10, mudancas };
}

export function montarRelatorio({ catalogo, app, tipo, plano, itens, nota, roteiro, data, comandos, recusas, anterior, valoresDaConta = [], nomesDeVariavel = [], valoresSensiveis = [] }) {
  const copiado = (texto) => limparDado(mascararValores(texto, valoresDaConta));
  // Nome de variável é citado como o aluno o escreveu (o VC-09 precisa dele exato); a máscara vale para o resto.
  const variaveis = new Set(nomesDeVariavel);
  // Exceção: nome que traz o valor de um segredo é mascarado; o segredo vale mais que o nome exato. Conta o valor de 4
  // caracteres ou mais e, de variável cifrada ou sensível, também o de 3 (o corte de mascararValores). Valor comum de
  // variável plain (MODO=API, DEBUG=1) não esconde o nome.
  const sensiveis = new Set(valoresSensiveis);
  const valoresLongos = valoresDaConta.filter((v) => String(v).trim().length >= 4 || (sensiveis.has(v) && String(v).trim().length >= 3));
  const nomeCopiado = (texto) => (variaveis.has(texto) ? limparDado(mascararValores(texto, valoresLongos)) : copiado(texto));
  const relatorio = {
    versao_catalogo: catalogo.versao,
    // A chave só existe no relatório da Cloudflare: o da Vercel fica no formato da S1.
    ...(catalogo.plataforma === 'cloudflare' ? { plataforma: 'cloudflare' } : {}),
    app: limparDado(app),
    tipo,
    plano: plano ?? 'nao_lido',
    nota: nota.nota,
    teto_aplicado: nota.teto_ativo,
    cobertura: nota.cobertura,
    data,
    refazer_ate: somarDias(data, DIAS_PARA_REFAZER),
    itens: itens.map((i) => ({
      id: i.id, nome: i.nome, nivel: i.nivel, peso: i.peso, valido: i.valido, estado: i.estado,
      detalhe: i.detalhe, nomes_da_conta: (i.nomes ?? []).map(nomeCopiado), ...(i.aviso ? { aviso: i.aviso } : {}),
    })),
    roteiro,
    pontos: { feitos: nota.pontos, total: nota.total },
    essenciais_pendentes: nota.essenciais_pendentes,
    comandos,
    recusas: (recusas ?? []).map((r) => ({ ...r, comando: copiado(r.comando) })),
  };
  const comparacao = compararComAnterior(anterior, relatorio);
  if (comparacao) relatorio.comparacao = comparacao;
  return relatorio;
}

const nomeDoItem = (relatorio, id) => relatorio.itens.find((i) => i.id === id)?.nome ?? id;

export function escreverMarkdown(relatorio, catalogo, { comPlataformaNoPasso = false } = {}) {
  const linhas = [];
  const cloudflare = catalogo.plataforma === 'cloudflare';
  linhas.push(`# Nota de segurança da plataforma — ${NOME_DA_PLATAFORMA[catalogo.plataforma] ?? 'Vercel'}`, '');
  linhas.push(`- **${cloudflare ? 'Zona' : 'App'}:** \`${relatorio.app}\` · **Tipo:** ${NOME_DO_TIPO[relatorio.tipo]} · **Plano:** ${relatorio.plano}`);
  linhas.push(`- **Nota:** **${notaBr(relatorio.nota)} de 10** · ${relatorio.cobertura.lidos} de ${relatorio.cobertura.total} itens conferidos`);
  if (relatorio.teto_aplicado) {
    linhas.push(`- **Enquanto faltar um item essencial, a nota não passa de 5. Faltam:** ${relatorio.essenciais_pendentes.map((id) => nomeDoItem(relatorio, id)).join(', ')}.`);
  }
  linhas.push(`- **Lido em:** ${dataBr(relatorio.data)} · **Refaça até:** ${dataBr(relatorio.refazer_ate)} (ou antes, se o tipo do app ou o plano mudar)`, '');
  if (relatorio.comparacao) {
    const c = relatorio.comparacao;
    linhas.push('## O que mudou desde a última leitura', '');
    if (c.nota_anterior !== null) linhas.push(`Antes ${notaBr(c.nota_anterior)} → agora ${notaBr(relatorio.nota)} (${c.delta >= 0 ? '+' : ''}${notaBr(c.delta)})`, '');
    for (const m of c.mudancas) linhas.push(`- ${m.nome}: ${rotuloDoEstado(m.antes)} → ${rotuloDoEstado(m.depois)}`);
    if (!c.mudancas.length) linhas.push('- Nenhum item mudou.');
    linhas.push('');
  }
  linhas.push('## Itens', '', '| Estado | Item | Nível | Detalhe |', '|---|---|---|---|');
  for (const i of relatorio.itens.filter((x) => x.valido)) {
    const nomes = i.nomes_da_conta.length ? ` (${i.nomes_da_conta.map((n) => marcarDado(n)).join(', ')})` : '';
    const aviso = i.aviso ? ` ⚠️ ${i.aviso}` : '';
    linhas.push(`| ${rotuloDoEstado(i.estado)} | ${i.nome} (${i.id}) | ${SIMBOLO_DO_NIVEL[i.nivel]} | ${i.detalhe}${nomes}${aviso} |`);
  }
  const foraDoTipo = relatorio.itens.filter((x) => !x.valido);
  if (foraDoTipo.length) linhas.push('', `${ESTADOS.nao_vale.simbolo} Não valem para o seu app: ${foraDoTipo.map((i) => i.nome).join(', ')}.`);
  linhas.push('', '## Passo a passo para subir a nota', '');
  if (!relatorio.roteiro.length) linhas.push('Nada a fazer: todos os itens que valem para o seu app estão feitos.');
  for (const p of relatorio.roteiro) {
    const plataforma = comPlataformaNoPasso ? `${NOME_DA_PLATAFORMA[catalogo.plataforma]} · ` : '';
    linhas.push(`### ${plataforma}${p.ordem}. ${p.nome} — sobe ${notaBr(p.sobe)} (nota vai a ${notaBr(p.nota_apos)})`, '');
    if (p.risco_alto) linhas.push(`- **Antes de começar:** ${p.risco_alto}`);
    linhas.push(`- **Onde:** ${p.caminho_painel}`, `- **Como:** ${p.como_fazer}`, `- **O que pode quebrar:** ${p.pode_quebrar}`, `- **Como desfazer:** ${p.desfazer}`);
    if (p.teste_depois) linhas.push(`- **Teste depois:** ${p.teste_depois}`);
    if (p.libera.length) linhas.push(`- **Também libera:** ${p.libera.map((id) => nomeDoItem(relatorio, id)).join(', ')}`);
    linhas.push('');
  }
  linhas.push('## Fora da nota (saber usar)', '');
  for (const f of catalogo.fora_da_nota) linhas.push(`- **${f.nome}:** ${f.orientacao}`);
  if (relatorio.recusas.length) {
    linhas.push('', '## Comandos recusados', '', 'Estes comandos não estão na lista de leitura e não foram executados:');
    for (const r of relatorio.recusas) linhas.push(`- \`${limparDado(r.comando)}\` — ${r.motivo}`);
  }
  linhas.push('', '_Este diagnóstico só leu a conta: nada foi alterado. A Nota de segurança do app (cabeçalhos, código, banco) é medida pela skill sdd-seguranca._', '');
  return linhas.join('\n');
}

export function escreverResumo(relatorio) {
  const pendentes = relatorio.itens.filter((i) => i.valido && i.estado !== 'feito');
  const linhas = [
    `NOTA ${notaBr(relatorio.nota)} de 10 · app ${marcarDado(relatorio.app)} · tipo ${relatorio.tipo} · plano ${relatorio.plano}`,
    `COBERTURA ${relatorio.cobertura.lidos}/${relatorio.cobertura.total} · TETO ${relatorio.teto_aplicado ? 'ativo' : 'não'} · REFAZER ATÉ ${dataBr(relatorio.refazer_ate)}`,
    `PENDENTES ${pendentes.map((i) => `${i.id}=${i.estado}`).join(' ') || 'nenhum'}`,
    `PRIMEIRO PASSO ${relatorio.roteiro[0] ? `${relatorio.roteiro[0].id} (+${notaBr(relatorio.roteiro[0].sobe)})` : 'nenhum'}`,
  ];
  for (const i of relatorio.itens) for (const n of i.nomes_da_conta) linhas.push(`NOME ${i.id} ${marcarDado(n)}`);
  if (relatorio.recusas.length) linhas.push(`RECUSADOS ${relatorio.recusas.length}`);
  return linhas.join('\n');
}
