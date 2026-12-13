// Avaliação: catálogo + leitura da conta + respostas do aluno → estado de cada item para o tipo de app.
import { PESO_POR_NIVEL, PREFIXOS_PUBLICOS, SEGREDO_NO_NAVEGADOR } from './estados.mjs';

const NOME_DE_SEGREDO = /KEY|SECRET|TOKEN|PASSWORD|SERVICE_ROLE|PRIVATE|CERT|CREDENTIAL/i;
const PALAVRAS_DE_CHAVE_PUBLICA = new Set(['PUBLISHABLE', 'ANON']);
const TIPOS_LEGIVEIS = new Set(['plain', 'encrypted']);
const PLANOS_PAGOS = new Set(['pro', 'enterprise']);
const PROTECAO_DE_PREVIEW = new Set(['all_except_custom_domains', 'all', 'prod_deployment_urls_and_all_previews', 'preview']);
const PROTECAO_DE_TUDO = new Set(['all']);

export const temPrefixoPublico = (nome) => PREFIXOS_PUBLICOS.some((p) => nome.toUpperCase().startsWith(p));

// PUBLISHABLE/ANON só isentam como palavra inteira do nome e nunca junto de uma palavra de segredo forte.
const chavePublicaDeclarada = (nome) => !SEGREDO_NO_NAVEGADOR.test(nome)
  && nome.toUpperCase().split(/[^A-Z0-9]+/).some((palavra) => PALAVRAS_DE_CHAVE_PUBLICA.has(palavra));

export function variaveisPublicasComSegredo(variaveis) {
  return variaveis.filter((v) => temPrefixoPublico(v.key) && SEGREDO_NO_NAVEGADOR.test(v.key)).map((v) => v.key);
}

export function segredosLegiveis(variaveis) {
  return variaveis.filter((v) => TIPOS_LEGIVEIS.has(v.type) && !temPrefixoPublico(v.key)
    && NOME_DE_SEGREDO.test(v.key) && !chavePublicaDeclarada(v.key)).map((v) => v.key);
}

export function segredosEmProducaoEPreview(variaveis) {
  return variaveis.filter((v) => v.type === 'sensitive'
    && v.target.includes('production') && v.target.includes('preview')).map((v) => v.key);
}

const feito = (detalhe = '') => ({ estado: 'feito', detalhe });
const falta = (detalhe = '', nomes = []) => ({ estado: 'falta', detalhe, nomes });
const naoLido = (detalhe) => ({ estado: 'nao_lido', detalhe });
const planoNaoTem = (detalhe) => ({ estado: 'plano_nao_tem', detalhe });

function exige(secao, leitura, motivo) {
  return leitura === null || leitura === undefined ? naoLido(motivo ?? `leitura de ${secao} falhou`) : null;
}

const REGRAS = {
  PLANO: ({ estado, tipo }) => {
    if (tipo === 'publico') return feito('site público pode ficar no plano gratuito');
    return exige('plano', estado.plano)
      ?? (PLANOS_PAGOS.has(estado.plano) ? feito(`plano ${estado.plano}`)
        : falta(`plano ${estado.plano}: app ${tipo === 'interno' ? 'interno' : 'para clientes'} pede o Pro`));
  },
  'AC-01': ({ estado }) => exige('checagem', estado.checagem?.semMfa)
    ?? (estado.checagem.semMfa === 0 ? feito() : falta(`${estado.checagem.semMfa} membro(s) sem MFA`)),
  'AC-04': ({ estado }) => exige('checagem', estado.checagem?.tokensSemValidade)
    ?? (estado.checagem.tokensSemValidade === 0 ? feito() : falta(`${estado.checagem.tokensSemValidade} token(s) sem validade`)),
  'VC-01': ({ estado }) => exige('proteção', estado.protecao)
    ?? (PROTECAO_DE_PREVIEW.has(estado.protecao.deploymentType) ? feito() : falta('pré-visualizações abertas')),
  'VC-02': ({ estado }) => exige('proteção', estado.protecao)
    ?? (PROTECAO_DE_TUDO.has(estado.protecao.deploymentType) ? feito() : falta('produção aberta a quem não é do time')),
  'VC-03': ({ estado }) => exige('projeto', estado.projeto)
    ?? (estado.projeto.protectedSourcemaps ? feito() : falta()),
  'VC-05': ({ estado }) => exige('proteção', estado.protecao)
    ?? (estado.protecao.gitForkProtection ? feito() : falta()),
  'VC-06': ({ estado }) => {
    const r = exige('projeto', estado.projeto);
    if (r) return r;
    const { optionsAllowlist, passwordProtection, bypassCount } = estado.projeto;
    if (optionsAllowlist || passwordProtection) return falta('exceção ligada: confira se ainda tem motivo');
    return bypassCount > 0 ? { ...feito(), aviso: `${bypassCount} bypass de automação: confirme que ainda é usado` } : feito();
  },
  'VC-07': ({ estado }) => (estado.regras?.negaPorIp ? feito('regra do firewall nega IP fora da lista') : null)
    ?? exige('projeto', estado.projeto)
    ?? (estado.projeto.trustedIps ? feito() : null)
    // Sem Trusted IPs, a falta só é certa se as regras do firewall foram lidas: a regra por IP é a outra saída.
    ?? exige('regras do firewall', estado.regras)
    ?? falta('acesso não restrito por IP'),
  'VC-08': ({ estado }) => {
    const r = exige('variáveis', estado.variaveis);
    if (r) return r;
    const nomes = segredosLegiveis(estado.variaveis);
    return nomes.length ? falta('segredo guardado como Config (legível)', nomes) : feito();
  },
  'VC-09': ({ estado }) => {
    if (estado.checagem?.expostasNoNavegador > 0) {
      const nomes = estado.variaveis ? variaveisPublicasComSegredo(estado.variaveis) : [];
      return falta('a checagem da Vercel acusou segredo enviado ao navegador', nomes);
    }
    const r = exige('variáveis', estado.variaveis);
    if (r) return r;
    const nomes = variaveisPublicasComSegredo(estado.variaveis);
    if (nomes.length) return falta('segredo enviado ao navegador', nomes);
    const expostas = estado.checagem?.expostasNoNavegador;
    if (expostas === null || expostas === undefined) return naoLido('a checagem da Vercel (security check) não foi lida');
    return expostas > 0 ? falta('a checagem da Vercel acusou segredo enviado ao navegador') : feito();
  },
  'VC-10': ({ estado }) => {
    const r = exige('variáveis', estado.variaveis);
    if (r) return r;
    const nomes = segredosEmProducaoEPreview(estado.variaveis);
    return nomes.length ? falta('o mesmo segredo vale em produção e em pré-visualização', nomes) : feito();
  },
  'VC-14': ({ estado }) => exige('regras', estado.regras)
    ?? (estado.regras.total > 0 ? { ...feito(`${estado.regras.total} regra(s)`), nomes: estado.regras.nomes } : falta('nenhuma regra personalizada')),
  'VC-15': ({ estado }) => exige('firewall', estado.firewall)
    ?? (estado.firewall.botProtection.enabled ? feito() : falta()),
  'VC-16': ({ estado }) => exige('firewall', estado.firewall)
    ?? (estado.firewall.aiBots.enabled && estado.firewall.aiBots.action !== 'allow' ? feito() : falta()),
  'VC-17': ({ estado }) => exige('firewall', estado.firewall)
    ?? (estado.firewall.owasp.requiresUpgrade ? planoNaoTem('OWASP é Enterprise (ou Pro em projeto Priority)')
      : estado.firewall.owasp.enabled ? feito() : falta()),
  'VC-18': ({ estado }) => exige('regras', estado.regras)
    ?? (estado.regras.rateLimit ? feito() : falta('nenhuma regra de rate limit')),
  'VC-22': ({ estado, resposta }) => {
    if (estado.plano === 'hobby') return planoNaoTem('teto de gasto é do Pro e do Enterprise');
    if (estado.plano === null) return naoLido('leitura do plano falhou');
    return resposta();
  },
  'VC-24': ({ estado }) => {
    const v = estado.vulns;
    if (v === null) return naoLido('leitura de vulnerabilidades falhou');
    if (!v.habilitado) return falta('Security Review não está ativado');
    return v.graves === 0 ? feito() : falta(`${v.graves} achado(s) crítico(s) ou alto(s) aberto(s)`);
  },
};

function responder(item, respostas) {
  const r = respostas?.[item.id];
  if (r === 'sim') return feito('confirmado por você');
  if (r === 'nao_se_aplica' && item.aceita_nao_se_aplica) return feito('não se aplica ao seu app');
  if (r === 'nao') return falta('você respondeu que não');
  return naoLido('pergunta sem resposta');
}

// Contexto do app declarado pelo aluno (--origem, --cabecalhos-no-codigo, --wordpress): tira o item da nota.
export const MOTIVO_DO_CONTEXTO = Object.freeze({
  origem_gerenciada: 'a origem é gerenciada pela plataforma (Vercel, Pages): não há servidor seu atrás da Cloudflare',
  cabecalhos_no_codigo: 'os cabeçalhos saem do código do app e contam na Nota do app',
  sem_wordpress: 'o site não é WordPress',
});

export function avaliarItens(catalogo, leitura, { tipo, respostas = {}, regras = REGRAS, contexto = [] }) {
  return catalogo.itens.map((item) => {
    const base = { id: item.id, nome: item.nome, nivel: item.nivel, peso: PESO_POR_NIVEL[item.nivel], fonte: item.fonte_leitura };
    if (!item.vale_para.includes(tipo)) return { ...base, valido: false, estado: 'nao_vale', detalhe: '', nomes: [] };
    const doContexto = (item.contexto_nao_vale ?? []).find((c) => contexto.includes(c));
    if (doContexto) return { ...base, valido: false, estado: 'nao_vale', detalhe: MOTIVO_DO_CONTEXTO[doContexto], nomes: [] };
    const regra = regras[item.id];
    const resposta = () => responder(item, respostas);
    const r = item.fonte_leitura === 'pergunta' && !regra ? resposta()
      : regra ? regra({ estado: leitura.estado, tipo, resposta, item, contexto }) : naoLido('sem regra de leitura');
    if (tipo === 'publico' && r.estado === 'plano_nao_tem') {
      return { ...base, valido: false, estado: 'nao_vale', detalhe: 'site público pode ficar no plano gratuito', nomes: [] };
    }
    const detalhe = r.estado === 'plano_nao_tem' && item.alternativa ? [r.detalhe, item.alternativa].filter(Boolean).join(' · ') : r.detalhe ?? '';
    return { ...base, valido: true, estado: r.estado, detalhe, nomes: r.nomes ?? [], aviso: r.aviso };
  });
}
