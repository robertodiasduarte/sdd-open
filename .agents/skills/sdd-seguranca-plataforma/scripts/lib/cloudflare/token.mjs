// Conferência do token da Cloudflare antes de qualquer leitura da zona (DESIGN S3, Decision 2).
// Passa só token ativo cujas permissões, todas, sejam de leitura; o que não dá para conferir é recusado.

const LEITURA = /\bRead\b|Read-Only/;
const ESCRITA = /\b(Write|Edit|Admin|Editor|Revoke|Purge|Run)\b/;
const FORMATO_DO_TOKEN = /^[A-Za-z0-9._~+/=-]{20,400}$/;
const MAXIMO_DE_NOMES = 5;
const EFEITOS_CONHECIDOS = new Set(['allow', 'deny']);
const TODAS_AS_ZONAS = /^com\.cloudflare\.api\.account\.(zone\.\*|\*)$/;

// Recurso pode vir aninhado: { conta: { 'com.cloudflare.api.account.zone.*': '*' } } = todas as zonas de uma conta.
const chavesDeRecurso = (recursos) => Object.entries(recursos ?? {}).flatMap(([k, v]) => [k, ...(v && typeof v === 'object' ? chavesDeRecurso(v) : [])]);

export function ehLeitura(nome) {
  return LEITURA.test(nome) && !ESCRITA.test(nome);
}

const CAMINHO_DO_TOKEN = 'Configurações do usuário › Credenciais de API › Tokens de API';

export const PASSOS_TOKEN_AUSENTE = (variavel) => [
  'Ainda não achei o token da Cloudflare. Faça, um por vez:',
  `1. Feche o agente (o token não passa pelo chat).`,
  `2. No terminal, rode: read -s ${variavel} && export ${variavel}   (no Windows: $env:${variavel} = [System.Net.NetworkCredential]::new('', (Read-Host -AsSecureString)).Password)`,
  '   Cole o token e tecle Enter. Nada aparece na tela: é assim mesmo.',
  '3. Abra o agente de novo nesta mesma janela do terminal.',
  '4. Peça: "continue a conferência da Cloudflare".',
  `Ainda não tem o token? O passo a passo está em references/token-cloudflare.md (${CAMINHO_DO_TOKEN}).`,
].join('\n');

function listarNomes(nomes) {
  const unicos = [...new Set(nomes)];
  const mostrados = unicos.slice(0, MAXIMO_DE_NOMES).join(', ');
  return unicos.length > MAXIMO_DE_NOMES ? `${mostrados} e mais ${unicos.length - MAXIMO_DE_NOMES}` : mostrados;
}

const recusa = (causa, conserto) => ({ ok: false, causa, conserto });

const CONSERTO_RECRIAR = `Conserto: em ${CAMINHO_DO_TOKEN}, crie um token novo com a lista de references/token-cloudflare.md e guarde-o de novo.`;
const CONSERTO_EDITAR = `Conserto: em ${CAMINHO_DO_TOKEN} › ⋯ › Editar, tire as permissões que não são de leitura (ou crie um token novo só de leitura).`;

export const dataBr = (iso) => String(iso).slice(0, 10).split('-').reverse().join('/');

// Rede, prazo, limite de chamadas (429) e erro do servidor (5xx) não dizem nada sobre o token: rodar de novo resolve.
const ehPassageira = (r) => !r.ok && (['rede', 'prazo', 'espera'].includes(r.erro) || /^http_5\d\d$/.test(r.erro ?? ''));
const PASSAGEIRA = { passageira: true };

async function verificar(executor) {
  const usuario = await executor.ler('verify-usuario', {});
  if (ehPassageira(usuario)) return PASSAGEIRA;
  if (usuario.ok && usuario.dados?.status === 'active' && /^[0-9a-f]{32}$/.test(usuario.dados?.id ?? '')) {
    return { dono: 'usuario', id: usuario.dados.id, expira: usuario.dados.expires_on ?? null };
  }
  if (usuario.ok && usuario.dados?.status) return { status: usuario.dados.status };
  const contas = await executor.ler('contas', {});
  if (ehPassageira(contas)) return PASSAGEIRA;
  if (!contas.ok || !Array.isArray(contas.dados)) return null;
  for (const conta of contas.dados.slice(0, 5)) {
    if (!/^[0-9a-f]{32}$/.test(conta?.id ?? '')) continue;
    const v = await executor.ler('verify-conta', { conta: conta.id });
    if (ehPassageira(v)) return PASSAGEIRA;
    if (v.ok && v.dados?.status === 'active' && /^[0-9a-f]{32}$/.test(v.dados?.id ?? '')) {
      return { dono: 'conta', conta: conta.id, id: v.dados.id, expira: v.dados.expires_on ?? null };
    }
    if (v.ok && v.dados?.status) return { status: v.dados.status };
  }
  return null;
}

function politicasValidas(dados) {
  if (!Array.isArray(dados?.policies)) return null;
  // effect fora de allow/deny ("Allow", "permit") ficaria fora da conferência: é formato que não reconheço, e recuso.
  const ok = dados.policies.every((p) => p && typeof p === 'object' && EFEITOS_CONHECIDOS.has(p.effect)
    && Array.isArray(p.permission_groups) && p.permission_groups.every((g) => typeof g?.name === 'string')
    && p.resources && typeof p.resources === 'object');
  // Sem nenhuma política allow com grupo, nada prova que o token só lê: lista vazia ou só deny é formato que recuso.
  return ok && dados.policies.some((p) => p.effect === 'allow' && p.permission_groups.length > 0) ? dados.policies : null;
}

function avisosDoToken({ politicas, verificado, permitidas }) {
  const avisos = [];
  const allow = politicas.filter((p) => p.effect === 'allow');
  const nomes = allow.flatMap((p) => p.permission_groups.map((g) => g.name));
  const aMais = nomes.filter((n) => !permitidas.has(n));
  if (aMais.length) avisos.push(`lê mais do que preciso: ${listarNomes(aMais)} (pode tirar em ⋯ › Editar)`);
  if (!verificado.expira) avisos.push('sem validade: este token conta no AC-04; defina uma data em ⋯ › Editar');
  const temGrupoDeZona = (p) => p.permission_groups.some((g) => /\bZone\b|\bDNS\b|SSL|WAF|Bot|Page Shield|Transform/.test(g.name));
  const todasAsZonas = allow.some((p) => temGrupoDeZona(p) && chavesDeRecurso(p.resources).some((r) => TODAS_AS_ZONAS.test(r)));
  if (todasAsZonas) avisos.push('vale para todas as zonas: o diagnóstico só precisa da zona do app');
  if (verificado.dono === 'conta') avisos.push('token da conta: o AC-04 não vê os tokens de usuário (crie um token de usuário)');
  return avisos;
}

// Devolve { ok:true, dono, conta?, id, expira, avisos } ou { ok:false, causa, conserto }.
export async function conferirToken(executor, { catalogo, tipo }) {
  const verificado = await verificar(executor);
  if (verificado?.passageira) return { ok: false, passageira: true };
  if (!verificado) return recusa('o token não foi aceito pela Cloudflare (inválido, apagado ou sem acesso).', CONSERTO_RECRIAR);
  if (verificado.status) {
    return recusa(`o token não está ativo (situação: ${String(verificado.status).slice(0, 20)}); pode ter vencido ou sido desativado.`, CONSERTO_RECRIAR);
  }
  const detalhes = verificado.dono === 'usuario'
    ? await executor.ler('token-usuario', { token: verificado.id })
    : await executor.ler('token-conta', { conta: verificado.conta, token: verificado.id });
  if (ehPassageira(detalhes)) return { ok: false, passageira: true };
  const politicas = detalhes.ok ? politicasValidas(detalhes.dados) : null;
  // Lista de políticas presente mas fora do formato (effect desconhecido, vazia, só deny): a causa é o formato.
  // Sem a lista, o mais provável é faltar a permissão de ler os tokens, e a mensagem de baixo diz qual.
  if (detalhes.ok && Array.isArray(detalhes.dados?.policies) && !politicas) {
    return recusa('as permissões do token vieram num formato que não reconheço; por segurança, não usei o token.', CONSERTO_RECRIAR);
  }
  if (!politicas) {
    const falta = verificado.dono === 'usuario' ? '"Tokens de API: Ler" na política de usuário' : '"Tokens de API: Ler" na política de conta';
    return recusa(`não deu para conferir as permissões do token (falta ${falta}).`, `Conserto: em ${CAMINHO_DO_TOKEN} › ⋯ › Editar, acrescente ${falta}; o valor do token não muda.`);
  }
  const fora = politicas.filter((p) => p.effect === 'allow').flatMap((p) => p.permission_groups.map((g) => g.name)).filter((n) => !ehLeitura(n));
  if (fora.length) return recusa(`o token tem permissão que não é só de leitura: ${listarNomes(fora)}.`, CONSERTO_EDITAR);
  const lista = [...catalogo.token.permissoes, ...(tipo === 'interno' ? catalogo.token.permissoes_app_interno ?? [] : [])];
  const permitidas = new Set(lista.map((p) => p.api));
  return { ok: true, dono: verificado.dono, conta: verificado.conta ?? null, id: verificado.id, expira: verificado.expira,
    avisos: avisosDoToken({ politicas, verificado, permitidas }) };
}

export function tokenComFormatoValido(valor) {
  return FORMATO_DO_TOKEN.test(String(valor ?? ''));
}
