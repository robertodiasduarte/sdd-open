// Regras da Cloudflare: uma função por item do catálogo, sobre o estado normalizado por leitura.mjs.
// Cada regra devolve { estado, detalhe, nomes? }; seção não lida (null) vira nao_lido, nunca feito.

const PLANOS_PAGOS = new Set(['pro', 'business', 'enterprise']);
const TLS_MINIMO_ACEITO = new Set(['1.2', '1.3']);
const TLS_1_3_LIGADO = new Set(['on', 'zrt']);
const HSTS_IDADE_MINIMA = 15552000;
const ACOES_DE_DESAFIO = new Set(['block', 'challenge', 'js_challenge', 'managed_challenge']);
const ACOES_CONTRA_ROBOS = new Set(['block', 'challenge', 'managed_challenge']);
const MOLDURA_PROIBIDA = new Set(['deny', 'sameorigin']);
const REFERRER_ACEITO = new Set(['no-referrer', 'same-origin', 'strict-origin', 'strict-origin-when-cross-origin']);
const OPERACOES_QUE_ENVIAM = new Set(['set', 'add']);
const WAF_GERENCIADO = /^Cloudflare (Managed Ruleset|Managed Free Ruleset|Free Managed Ruleset)$/;
const WAF_GRATUITO = /^Cloudflare (Managed Free Ruleset|Free Managed Ruleset)$/;
const OWASP = 'Cloudflare OWASP Core Ruleset';
const SO_CREDENCIAL_VAZADA = /^\s*\(?\s*cf\.waf\.credential_check\.[a-z_.]+\s*\)?\s*$/;
const GRUPOS_DE_ALERTA = Object.freeze({
  'ataque DDoS': ['dos_attack_l4', 'dos_attack_l7', 'advanced_ddos_attack_l4_alert', 'advanced_ddos_attack_l7_alert'],
  'certificado': ['universal_ssl_event_type', 'dedicated_ssl_certificate_event_type', 'custom_ssl_certificate_event_type'],
  'origem fora do ar': ['real_origin_monitoring', 'health_check_status_notification'],
});

const feito = (detalhe = '') => ({ estado: 'feito', detalhe });
const falta = (detalhe = '', nomes = []) => ({ estado: 'falta', detalhe, nomes });
const naoLido = (detalhe) => ({ estado: 'nao_lido', detalhe });
const planoNaoTem = (detalhe) => ({ estado: 'plano_nao_tem', detalhe });

// Devolve nao_lido quando alguma seção pedida não foi lida; senão null (e a regra segue).
function exige(...secoes) {
  const faltando = secoes.filter(([, valor]) => valor === null || valor === undefined).map(([nome]) => nome);
  return faltando.length ? naoLido(`leitura de ${faltando.join(' e ')} falhou`) : null;
}

const VALE_PARA_TODAS = (r) => String(r.expression ?? '').trim() === 'true';
const regrasAtivas = (fase) => (fase ?? []).filter((r) => r.ativa);
const pulaTudo = (r) => r.pulaORestoDaFase && VALE_PARA_TODAS(r);
// As regras ativas que de fato rodam: um skip para todas as requisições pula o resto da fase.
function regrasQueRodam(fase) {
  const ativas = regrasAtivas(fase);
  const corte = ativas.findIndex(pulaTudo);
  return corte === -1 ? ativas : ativas.slice(0, corte);
}
// O conjunto gerenciado só conta se roda para todo o site: sem condição, sem override que o desligue e sem um skip
// para todas as requisições antes dele (que pula o resto da fase). Lado seguro, como no CF-21.
function executa(fase, gerenciados, nome) {
  for (const r of regrasAtivas(fase)) {
    if (pulaTudo(r)) return false;
    if (r.action === 'execute' && r.executa && nome.test(gerenciados[r.executa] ?? '') && VALE_PARA_TODAS(r) && !r.desligaPorOverride) return true;
  }
  return false;
}
const contem = (texto, trecho) => texto.toLowerCase().includes(trecho);
// CF-14 lê a expressão sem avaliá-la. Conta só a regra que olha o caminho (http.request.uri) e não junta outra condição
// com and, &&, not, ! nem nega o caminho (ne, !=): uma condição a mais (um IP, um país) pode fazer a regra nunca pegar
// o ataque, e a negação bloqueia tudo menos ele. Lado seguro.
const CONDICAO_A_MAIS = /\band\b|&&|\bnot\b|!|\bne\b/i;
const soPeloCaminho = (expressao, trecho) => {
  const e = String(expressao ?? '');
  return contem(e, trecho) && contem(e, 'http.request.uri') && !CONDICAO_A_MAIS.test(e);
};

// Conta só o que vale para toda resposta: regra com condição (um caminho, um host) não prova que o visitante recebe o
// cabeçalho, e a ficha manda criar a regra "para todas as requisições". Regra com condição que mexe num cabeçalho
// (troca ou remove) deixa esse cabeçalho incerto em parte do site: ele sai da conta (lado seguro).

function cabecalhosEnviados(fase) {
  const enviados = {};
  for (const r of regrasAtivas(fase)) {
    if (r.action !== 'rewrite' || !r.cabecalhos) continue;
    for (const [nome, h] of Object.entries(r.cabecalhos)) {
      if (OPERACOES_QUE_ENVIAM.has(h.operacao) && VALE_PARA_TODAS(r)) enviados[nome] = h.valor.trim().toLowerCase();
      else delete enviados[nome];
    }
  }
  return enviados;
}

// frame-ancestors só conta quando restringe: com valor, sem curinga (* ou *.algo) e sem esquema solto (https:).
function molduraRestrita(csp) {
  const m = /(?:^|;)\s*frame-ancestors\b([^;]*)/.exec(csp ?? '');
  if (!m) return false;
  const fontes = m[1].trim().split(/\s+/).filter(Boolean);
  return fontes.length > 0 && fontes.every((f) => !f.includes('*') && !/^[a-z][a-z0-9+.-]*:$/.test(f));
}

// Critérios de valor das sondas A13 (sdd/bin/seguranca-app.sh), aplicados à regra lida na API.
function cabecalhosQueFaltam(enviados, nosniffDaZona) {
  const faltam = [];
  const moldura = MOLDURA_PROIBIDA.has(enviados['x-frame-options']) || molduraRestrita(enviados['content-security-policy']);
  if (!moldura) faltam.push('X-Frame-Options');
  if (!REFERRER_ACEITO.has(enviados['referrer-policy'])) faltam.push('Referrer-Policy');
  if (!enviados['permissions-policy']) faltam.push('Permissions-Policy');
  if (enviados['x-content-type-options'] !== 'nosniff' && !nosniffDaZona) faltam.push('X-Content-Type-Options');
  return faltam;
}

function avaliarTokens(tokens) {
  const lidas = [tokens?.usuario, tokens?.conta].filter(Boolean);
  const semValidade = lidas.reduce((soma, l) => soma + l.semValidade, 0);
  if (semValidade > 0) return falta(`${semValidade} token(s) ativo(s) sem data de validade`);
  if (lidas.some((l) => l.ilegiveis > 0)) return naoLido('a data de validade de algum token veio num formato que não reconheço');
  if (lidas.length < 2) return naoLido('faltou ler a lista de tokens do usuário ou a da conta');
  return feito();
}

export const REGRAS_CLOUDFLARE = Object.freeze({
  PLANO: ({ estado, tipo }) => {
    if (tipo === 'publico') return feito('site público pode ficar no plano gratuito');
    if (!estado.plano || estado.plano === 'desconhecido') return naoLido('o plano da zona não foi lido');
    return PLANOS_PAGOS.has(estado.plano) ? feito(`plano ${estado.plano}`)
      : falta(`plano ${estado.plano}: app ${tipo === 'interno' ? 'interno' : 'para clientes'} pede o Pro`);
  },
  'CF-01': ({ estado }) => exige(['configurações', estado.settings])
    ?? (estado.settings.ssl === 'strict' ? feito('modo Full (strict)') : falta(`modo ${estado.settings.ssl ?? 'desconhecido'}`)),
  'CF-02a': ({ estado }) => exige(['configurações', estado.settings])
    ?? (estado.settings.always_use_https === 'on' ? feito() : falta('o site ainda aceita http://')),
  'CF-02b': ({ estado }) => exige(['configurações', estado.settings])
    ?? (estado.settings.automatic_https_rewrites === 'on' ? feito() : falta()),
  'CF-03': ({ estado }) => exige(['configurações', estado.settings])
    ?? (TLS_MINIMO_ACEITO.has(estado.settings.min_tls_version) && TLS_1_3_LIGADO.has(estado.settings.tls_1_3)
      ? feito(`TLS mínimo ${estado.settings.min_tls_version}`) : falta(`TLS mínimo ${estado.settings.min_tls_version ?? '?'}, TLS 1.3 ${estado.settings.tls_1_3 ?? '?'}`)),
  'CF-05': ({ estado }) => exige(['configurações', estado.settings])
    ?? (estado.settings.hsts.enabled && estado.settings.hsts.max_age >= HSTS_IDADE_MINIMA ? feito()
      : falta(estado.settings.hsts.enabled ? `max-age ${estado.settings.hsts.max_age} abaixo de ${HSTS_IDADE_MINIMA}` : 'HSTS desligado')),
  'CF-06': ({ estado, contexto = [] }) => {
    const r = exige(['DNS', estado.dns]);
    if (r) return r;
    const site = contexto.includes('origem_gerenciada') ? [] : (estado.dns.siteSemProxy ?? []);
    const expostos = [...new Set([...estado.dns.expostos, ...site])];
    return expostos.length === 0 ? feito()
      : falta('registro sem proxy deixa à vista o endereço do servidor (o do site, ou o mesmo de um com proxy)', expostos);
  },
  'CF-07': ({ estado }) => exige(['DNSSEC', estado.dnssec])
    ?? (estado.dnssec.status === 'active' ? feito()
      : estado.dnssec.status === 'pending' ? falta('falta o DS no registro do domínio') : falta('DNSSEC desligado')),
  'CF-08': ({ estado }) => exige(['DNS', estado.dns])
    ?? (estado.dns.caa > 0 ? feito(`${estado.dns.caa} registro(s) CAA`) : falta('nenhum registro CAA')),
  'CF-09': ({ estado }) => {
    const r = exige(['DNS', estado.dns]);
    if (r) return r;
    const faltam = [!estado.dns.spf && 'SPF terminando em -all ou ~all', !estado.dns.dmarc && 'DMARC com p=quarantine ou p=reject'].filter(Boolean);
    return faltam.length ? falta(`falta ${faltam.join(' e ')}`) : feito();
  },
  'CF-10': ({ estado, resposta }) => {
    const r = resposta();
    const candidatos = estado.dns?.candidatosOrfaos ?? [];
    if (r.estado !== 'nao_lido' || !candidatos.length) return r;
    return { ...r, detalhe: `confira se estes registros ainda servem: ${candidatos.length} candidato(s)`, nomes: candidatos };
  },
  'CF-11': ({ estado }) => {
    const r = exige(['conjuntos de regras', estado.fases.managed]);
    if (r) return r;
    if (executa(estado.fases.managed, estado.gerenciados, WAF_GERENCIADO)) return feito();
    // No Free o conjunto gratuito roda sem regra listada; desligado, desligado por override, restrito por condição ou
    // pulado por um skip ativo para todas, ele não vale como ligado (lado seguro).
    const gratuitoDesligado = estado.fases.managed.some((x) => (x.ativa && pulaTudo(x))
      || (WAF_GRATUITO.test(estado.gerenciados[x.executa] ?? '') && (!x.ativa || x.desligaPorOverride || !VALE_PARA_TODAS(x))));
    if (estado.plano === 'free' && !gratuitoDesligado) return feito('o conjunto gratuito vem ligado no plano Free');
    return falta('o WAF gerenciado não está ligado');
  },
  'CF-12': ({ estado }) => {
    if (estado.plano === 'free') return planoNaoTem('o OWASP Core Ruleset é do Pro em diante');
    return exige(['conjuntos de regras', estado.fases.managed])
      ?? (executa(estado.fases.managed, estado.gerenciados, new RegExp(`^${OWASP}$`)) ? feito() : falta('OWASP não está ligado'));
  },
  'CF-13': ({ estado }) => exige(['credenciais vazadas', estado.credenciais])
    ?? (estado.credenciais.enabled === true ? feito() : falta()),
  'CF-14': ({ estado }) => {
    const r = exige(['regras personalizadas', estado.fases.custom]);
    if (r) return r;
    const ativas = regrasQueRodam(estado.fases.custom);
    const xmlrpc = ativas.some((x) => x.action === 'block' && soPeloCaminho(x.expression, 'xmlrpc.php'));
    const login = ativas.some((x) => ACOES_DE_DESAFIO.has(x.action) && soPeloCaminho(x.expression, 'wp-login.php'));
    // wp-config e .env: os dois bloqueados, numa regra só ou em duas.
    const bloqueia = (trecho) => ativas.some((x) => x.action === 'block' && soPeloCaminho(x.expression, trecho));
    const caminhos = bloqueia('wp-config') && bloqueia('.env');
    const faltam = [!xmlrpc && 'bloqueio do xmlrpc.php', !login && 'desafio no wp-login.php', !caminhos && 'bloqueio de wp-config e .env'].filter(Boolean);
    return faltam.length ? falta(`falta ${faltam.join(', ')}; se o site não é WordPress, diga e o item sai da nota`) : feito();
  },
  'CF-17': ({ estado }) => exige(['rate limit', estado.fases.ratelimit])
    ?? (regrasAtivas(estado.fases.ratelimit).some((x) => !SO_CREDENCIAL_VAZADA.test(x.expression))
      ? feito() : falta('nenhuma regra de rate limit além da de credencial vazada')),
  'CF-18': ({ estado }) => {
    const r = exige(['robôs', estado.bots], ['configurações', estado.settings]);
    if (r) return r;
    const robos = estado.plano === 'free' ? estado.bots.fight_mode : ACOES_CONTRA_ROBOS.has(estado.bots.sbfm_definitely_automated);
    const faltam = [!robos && 'proteção contra robôs automatizados', estado.settings.browser_check !== 'on' && 'Browser Integrity Check'].filter(Boolean);
    return faltam.length ? falta(`falta ${faltam.join(' e ')}`) : feito();
  },
  'CF-19': ({ estado }) => exige(['robôs', estado.bots])
    ?? (estado.bots.ai_bots_protection === 'block' ? feito() : falta('robôs de IA liberados')),
  'CF-21': ({ estado }) => {
    const r = exige(['cabeçalhos', estado.fases.headers], ['configurações', estado.settings]);
    if (r) return r;
    const faltam = cabecalhosQueFaltam(cabecalhosEnviados(estado.fases.headers), estado.settings.nosniff);
    return faltam.length ? falta('cabeçalho de segurança faltando ou com valor fraco', faltam) : feito();
  },
  'CF-22': ({ estado }) => exige(['trava de origem', estado.aop])
    ?? (estado.aop.enabled === true ? feito() : falta()),
  'CF-24': ({ estado }) => {
    const r = exige(['notificações', estado.alertas]);
    if (r) return r;
    const ligados = new Set(estado.alertas.tipos);
    const faltam = Object.entries(GRUPOS_DE_ALERTA).filter(([, tipos]) => !tipos.some((t) => ligados.has(t))).map(([grupo]) => grupo);
    return faltam.length ? falta('falta alerta de', faltam) : feito();
  },
  'CF-25': ({ estado }) => exige(['Page Shield', estado.pageShield])
    ?? (estado.pageShield.enabled === true ? feito() : falta()),
  'CF-16': ({ estado }) => exige(['Access', estado.access])
    ?? (estado.access.apps > 0 ? feito(`${estado.access.apps} aplicativo(s) self-hosted no Access; confira se um cobre o caminho administrativo`)
      : falta('nenhum aplicativo self-hosted no Access')),
  'AC-01': ({ estado }) => exige(['membros', estado.membros])
    ?? (estado.membros.semMfa === 0 ? feito() : falta(`${estado.membros.semMfa} membro(s) sem MFA`)),
  'AC-04': ({ estado }) => avaliarTokens(estado.tokens),
});
