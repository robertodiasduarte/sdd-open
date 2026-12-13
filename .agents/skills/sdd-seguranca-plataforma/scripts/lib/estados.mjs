// Constantes únicas da Nota de segurança da plataforma: estados de item, tipos de app e pesos por nível.

export const ESTADOS = Object.freeze({
  feito: Object.freeze({ simbolo: '✅', rotulo: 'feito' }),
  falta: Object.freeze({ simbolo: '❌', rotulo: 'falta' }),
  plano_nao_tem: Object.freeze({ simbolo: '💲', rotulo: 'seu plano não tem' }),
  nao_lido: Object.freeze({ simbolo: '❔', rotulo: 'não consegui ler' }),
  nao_vale: Object.freeze({ simbolo: '➖', rotulo: 'não vale para o seu app' }),
});

export const TIPOS_DE_APP = Object.freeze(['interno', 'cliente', 'publico']);

export const NOME_DO_TIPO = Object.freeze({
  interno: 'interno (só a equipe usa)',
  cliente: 'para clientes (clientes entram com login)',
  publico: 'público (site aberto, sem login)',
});

export const PESO_POR_NIVEL = Object.freeze({ essencial: 3, recomendado: 2, maximo: 1 });

export const SIMBOLO_DO_NIVEL = Object.freeze({ essencial: '🟢', recomendado: '🟡', maximo: '🔴' });

export const TETO_SEM_ESSENCIAL = 5;

export const DIAS_PARA_REFAZER = 90;

export const RESPOSTAS_VALIDAS = Object.freeze(['sim', 'nao', 'nao_sei', 'nao_se_aplica']);

export function rotuloDoEstado(estado) {
  const e = ESTADOS[estado];
  if (!e) throw new Error(`estado desconhecido: ${estado}`);
  return `${e.simbolo} ${e.rotulo}`;
}

// Nomes de variável: prefixo que o framework envia ao navegador e palavra que indica segredo (sem distinguir maiúsculas).
export const PREFIXOS_PUBLICOS = Object.freeze(['NEXT_PUBLIC_', 'VITE_', 'REACT_APP_', 'PUBLIC_', 'EXPO_PUBLIC_', 'NUXT_PUBLIC_']);
export const SEGREDO_NO_NAVEGADOR = /SECRET|PRIVATE|SERVICE_ROLE|PASSWORD|TOKEN/i;
