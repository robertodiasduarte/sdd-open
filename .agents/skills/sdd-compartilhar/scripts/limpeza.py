"""limpeza.py — tira da CÓPIA o dado privado e a instrução escondida, e avisa da ordem visível.

Nunca recebe o caminho do original: só texto entra e só texto sai. O relato traz linha e tipo, jamais o trecho. As
regras de dígito verificador, e-mail, chave e caractere invisível são as do pacote (docs-varredura.py, segredos.py e
seguranca-skill.py), importadas; sem um deles, `carregar` falha e nada é copiado (DESIGN, Decision 3).
Só biblioteca padrão, Python 3.9. Não usa rede.
"""
import importlib.util
import os
import re
import sys
import unicodedata

MAX_PASSADAS = 5
JANELA, SOBRA = 2000, 500   # linha maior que isto é olhada por partes: a regra de atribuição cresce com o quadrado
RETIRADA = "[linha retirada]"


class SemDetector(Exception):
    """Falta um detector do pacote, ou ele não carrega. args: (caminho relativo,)."""


class NaoEstabiliza(Exception):
    """Depois de MAX_PASSADAS ainda havia corte: o texto não é confiável."""


class Detectores:
    def __init__(self, docs, segredos, auditor):
        self.docs, self.segredos, self.auditor = docs, segredos, auditor
        self.rx_chave = re.compile(segredos.S11_EMBUTIDA)


def _modulo(raiz, rel, precisa):
    caminho = os.path.join(raiz, *rel.split("/"))
    nome = "sdd_compartilhar_" + re.sub(r"\W", "_", rel)
    antes, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec = importlib.util.spec_from_file_location(nome, caminho)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[nome] = mod
        spec.loader.exec_module(mod)
    except (Exception, SystemExit):
        raise SemDetector(rel)
    finally:
        sys.dont_write_bytecode = antes
    if any(not hasattr(mod, p) for p in precisa):
        raise SemDetector(rel)
    return mod


def carregar(raiz):
    return Detectores(
        _modulo(raiz, "sdd/bin/docs-varredura.py", ("cpf_valido", "EMAIL", "email_ok")),
        _modulo(raiz, ".agents/skills/sdd-release/scripts/segredos.py", ("S11_EMBUTIDA", "achados_da_linha")),
        _modulo(raiz, "sdd/bin/seguranca-skill.py", ("INVISIVEIS", "aplicar_regras")))


# ── o que falta nos detectores do pacote ─────────────────────────────────────────────────────────────────────────
# entre os blocos de um documento colado de planilha, PDF ou Word: até 4 separadores, com hífen, ponto e barra largos
SEP = r"(?:[.,\s_*\\/\u00b7\u2022\u0300-\u036f\u2010-\u2015\u2212\ufe58\ufe63\uff0d\uff0e\uff0f-]|&nbsp;|&#4[56];|%2[0DdEe]){0,4}"
CPF = re.compile(r"(?<!\d)\d{3}" + SEP + r"\d{3}" + SEP + r"\d{3}" + SEP + r"\d{2}(?!\d)")
CPF_ESPACADO = re.compile(r"(?<!\d)(?<!\d )\d(?: \d){10}(?! ?\d)")
AN = r"[A-Za-z0-9\uff10-\uff19\uff21-\uff3a\uff41-\uff5a]"
CNPJ = re.compile(r"(?:(?<!" + AN + r")|(?<=[Cc][Nn][Pp][Jj]))" + SEP.join(
    AN + "{%d}" % n for n in (2, 3, 3, 4)) + SEP + r"\d{2}(?!" + AN + ")")
OUTRAS_CHAVES = re.compile(
    r"(?<![A-Za-z0-9_-])eyJ[A-Za-z0-9_-]{10,4000}\.[A-Za-z0-9_-]{10,4000}\.[A-Za-z0-9_-]{10}"
    r"|\b(?:xox[abeprs]|xapp)-(?=[A-Za-z0-9-]{0,200}[0-9])[A-Za-z0-9-]{10,200}"
    r"|\bAIza[0-9A-Za-z_-]{35}|\bsbp_[A-Za-z0-9]{40}|\bglpat-[\w-]{20,200}|\bhf_[A-Za-z0-9]{30,100}"
    r"|\bgh[oprsu]_[A-Za-z0-9]{30,255}|\b[srp]k_(?:test|live)_[A-Za-z0-9]{10,200}|\bdo[opr]_v1_[a-f0-9]{40,100}"
    r"|hooks\.slack\.com/services/[A-Za-z0-9/]{20,100}|\b[0-9]{8,10}:[A-Za-z0-9_-]{35}(?![A-Za-z0-9_-])"
    r"|\b[Bb]asic[ \t]{1,4}(?=[A-Za-z0-9+/]{0,400}[0-9])(?=[A-Za-z0-9+/]{0,400}[A-Z])[A-Za-z0-9+/]{16,400}={0,2}(?![A-Za-z0-9+/])"
    r"|\bsk-(?=[A-Za-z0-9]{0,200}[0-9])[A-Za-z0-9]{20,200}|\bvercel_[A-Za-z0-9]{20,100}|\b(?:SK|AC)[a-f0-9]{32}\b"
    r"|\bnpm_[A-Za-z0-9]{36}|\bGOCSPX-[\w-]{20,100}|\bwhsec_[A-Za-z0-9+/]{16,200}|\bSG\.[\w-]{16,100}\.[\w-]{16,100}"
    r"|\b[Bb]earer[ \t]{1,4}[\"'`]?(?=[A-Za-z0-9._~+/=-]{0,500}[0-9])(?=[A-Za-z0-9._~+/=-]{0,500}[A-Za-z])[A-Za-z0-9._~+/=-]{20,500}")
URL_COM_SENHA = re.compile(r"\b[A-Za-z][A-Za-z0-9+.-]{1,20}://[^\s:@/]{0,100}:([^\s@/]{1,200})@")
# o valor INTEIRO é um lugar a preencher ou o nome de uma variável; um pedaço com cara de exemplo não isenta
SENHA_DE_EXEMPLO = re.compile(r"(?i)^(?:password|passwd|pass|pwd|senha|secret|segredo|token|x{3,}|\*{3,}|…|\.{3,}|<(?:[^<>]*[-_ ][^<>]*|(?-i:[A-Z0-9]+))>|\{+[^{}]*\}+|\[(?:[^\[\]]*[-_ ][^\[\]]*|(?-i:[A-Z0-9]+))\]"
                              r"|\$\{\{?[ \w.:-]*\}{1,2}|(?-i:\$[A-Z_]{2,})|(?:os\.environ|process\.env|secrets|env)[.\[(][\w.\"'()\[\]]*)$")
PALAVRA_DE_SEGREDO = re.compile(r"(?i)api[ _-]?key|chave|secret|passw|passe\b|credencia|pwd|senha|token|private[_-]?key|access[ _-]?key")
# senha escrita como gente escreve em Markdown: "**Senha:** x", "Senha do banco: `x`", "| senha | x |", "Senha -> x"
ROTULO = (r"(?i:(?<![A-Za-z0-9])(?:senhas?|passwords?|passwd|pwd|tokens?|api[ _-]?keys?|chaves? (?:secretas?|de api|da api|api|de acesso)|(?:client|app)?[ _-]?secrets?|access[ _-]?keys?|palavras?-passe|credencia(?:l|is)))"
          r"(?![A-Za-z0-9])")
ENTRE = r"[ \t*_`\"']{0,6}"
ROTULO_SENHA = re.compile(ROTULO + r"[^:=|;.\n\uff1a>\u2192]{0,40}?" + ENTRE + r"(?:[:=\uff1a]|[-=]>|\u2192| [\u2013\u2014] )" + ENTRE + r"([^\s|]{8,200})"
                          r"|(?:^|\|)[ \t>*_`]{0,6}(?:\w{1,12} )?" + ROTULO + r"[^:=|\n]{0,40}\|" + ENTRE + r"([^\s|]{8,200})")
ROTULO_NO_FIM = re.compile(ROTULO + r"[^:=|;.\n\uff1a>\u2192]{0,40}?" + ENTRE + r"(?:[:=\uff1a]|[-=]>|\u2192| [\u2013\u2014] )" + ENTRE + r"\r?$")
VALOR_SO = re.compile(r"^[ \t>*_`\"'-]{0,12}([^\s|]{8,200})\s*$")
# o rótulo no cabeçalho da tabela ou no título, em qualquer ponto ("Access token", "api_token", "Senha do banco de dados"). O plural
# "tokens" fora do começo é contagem ("Custo em tokens")
COLUNA_SENHA = re.compile(r"^[ \t*_`]*" + ROTULO + r"[^|]{0,60}$")
ROTULO_NO_MEIO = re.compile(r"^(?=[^|]{1,80}$)[^|]*?(?!(?i:tokens))" + ROTULO)
PULA_MARCA = "#>*_`- \t\r:"
PULA = re.compile(r"^[ \t>]{0,8}(?:`{3,}\w*|~{3,}\w*|-{3,}|={3,})?[ \t]*\r?$")   # o traço também sublinha título
NUMERACAO = re.compile(r"^(?:\d{1,3}(?:\.\d{1,3}){0,4}[.)]?|[A-Za-z][.)])[ \t]+")   # "2. Senha do banco", "1.2. Token da API"
LOGIN_E_SENHA = re.compile(r"(?i)\b(?:usu[aá]rio|login|user)\b[^:\n|]{0,20}\bsenha\b[^:\n|]{0,10}:[ \t*_`]{0,6}\S{1,60}[ \t/]{1,3}([^\s|]{8,200})")
PEM_INICIO = re.compile(r"-----BEGIN [A-Z0-9 ]{0,40}PRIVATE KEY(?: BLOCK)?-----")
PEM_FIM = re.compile(r"-----END [A-Z0-9 ]{0,40}PRIVATE KEY(?: BLOCK)?-----")
PEM_CORPO = re.compile(r"^[\s>|*\"'`+-]{0,20}[A-Za-z0-9+/=]{1,4000}[\s\"'`,;|\\n]{0,20}$")
PEM_CABECALHO = re.compile(r"^\s*(?:Proc-Type|DEK-Info|Version|Comment)\s*:")

DDDS = {"11", "12", "13", "14", "15", "16", "17", "18", "19", "21", "22", "24", "27", "28", "31", "32", "33", "34", "35",
        "37", "38", "41", "42", "43", "44", "45", "46", "47", "48", "49", "51", "53", "54", "55", "61", "62", "63", "64",
        "65", "66", "67", "68", "69", "71", "73", "74", "75", "77", "79", "81", "82", "83", "84", "85", "86", "87", "88",
        "89", "91", "92", "93", "94", "95", "96", "97", "98", "99"}
# o que encosta no número, dos dois lados, quem julga é _fone_br: com parêntese ou separador não há como ser código
FONE = re.compile(r"(?:(?<![\w.,/+-])|(?<=[A-Za-zÀ-ÿ\"][.,/-])|(?<= -)|(?=\(0?[1-9][0-9]\)))(?P<pais>\+?55[ .-]?)?(?:(?P<abre>\(0?)|0(?=[1-9][0-9][ .-]))?(?P<ddd>[1-9][0-9])(?P<fecha>\))?(?P<s1>[ .-]{0,2})"
                  r"(?P<a>9[ .-]?[0-9]{4}|[2-5][0-9]{3})(?P<s2> ?[.-] ?| )?(?P<b>[0-9]{4})(?![0-9])")
# depois de um telefone e uma barra: outro número, com ou sem DDD, ou só o final dele. Data depois da barra fica
FONE_MAIS = re.compile(r" ?/ ?(?:\+?55[ .-]?)?(?:\(0?[1-9][0-9]\)[ .-]{0,2}|0?[1-9][0-9][ .-]{0,2})?(?:9[ .-]?[0-9]{4}|[2-5][0-9]{3})(?: ?[.-] ?| )?[0-9]{4}(?![0-9])"
                       r"| ?/ ?[0-9]{4}(?![0-9]|[ .-][0-9]|/[0-9]{1,2}(?![0-9]))|/[0-9]{1,3}(?![0-9]|[ ./-][0-9]| de )")
# a palavra que diz que o número seguinte é telefone: com ela, o fixo sai também sem separador
FONE_DITO = re.compile(r"(?i)(?<![A-Za-zÀ-ÿ])(?:tele(?:fones?|fax)(?: fixo)?|fones?|tel|fax|fixo(?=:)|cel(?:ular)?|whats(?:app)?|zap|contatos?)(?![A-Za-zÀ-ÿ])"
                       r"(?:\W{0,8}|[^\d\n|;.]{0,30}[:=]\W{0,4}|\W{0,4}n[ºo°.]{1,2}\W{0,3})$")
# 011 9…, (0xx11) …, wa.me/55…, o fixo só com espaços e o celular sem DDD
FONE_OUTRO = re.compile(r"(?<![\w.,+-])(?:(?:https?://)?(?:wa\.me/|api\.whatsapp\.com/send\?phone=)\+?[0-9]{10,15}"
                        r"|(?<!/)[1-9][0-9]/9[0-9]{4}-?[0-9]{4}|(?<!/)(?:\(0(?:xx|[0-9]{2})?[1-9][0-9]\)[ .-]{0,2}|0(?:xx)?[1-9][0-9][ .-]{1,2})(?:9[ .]?[0-9]{4}|[2-5][0-9]{3})[ .-]?[0-9]{4}"
                        r"|(?<!/)[1-9][0-9] [2-5][0-9]{3} [0-9]{4}|(?<!/)9[0-9]{4}-[0-9]{4})(?![\w-]|[.,][0-9])")
FONE_FORA = re.compile(r"(?<![\w+])\+[1-9][0-9]{0,2}(?:[ .-]?\(?[0-9]{1,4}\)?){2,6}(?![\w])")
# onde um caminho do computador começa; onde ele acaba quem decide é _fim_do_caminho, porque pasta tem espaço e parêntese
CAMINHO = re.compile(r"(?:(?<=[ \t]-v)|(?<![\w./\\-]))(?<!http:)(?<!https:)(?:file:/{2,3})?(?:"
                     r"(?:[A-Za-z]:|/mnt/[a-z]|/[a-z](?=/Users))?[\\/]{1,2}(?:Users|home|Usuários|Documents and Settings)[\\/]{1,2}(?=[^\s\"'`<>|)\]}$*{])"
                     r"|/Volumes/(?=\w)|/root/(?=[\w.])|[A-Za-z]:(?:\\{1,2}(?=\w)|/(?=\w{2}))|/mnt/[a-z]/(?=\w)|(?i:%(?:USERPROFILE|HOMEPATH|OneDrive)%|\$env:(?:USERPROFILE|HOMEPATH|OneDrive))[\\/]{1,2}(?=\w)"
                     r"|(?:~|\$HOME|\$\{HOME\})/(?=[A-ZÀ-Ý]|(?i:clientes?|documents|documentos|desktop|downloads|dropbox|onedrive)\b)|\\\\(?:[0-9]{1,3}(?:\.[0-9]{1,3}){3}\\(?=\w)|[A-Za-z0-9][\w.-]{1,60}\\(?=\w)))")
FECHA = {"`": "`", '"': '"', "'": "'", "<": ">", "(": ")", "[": "]"}
PASTA = re.compile(r"[^\\/]{1,80}[\\/]{1,2}")
FORA_DO_CAMINHO = re.compile(r"[\n\r|`\"<>*?{}]|:(?!\\)")
EXTENSAO = re.compile(r"\.[A-Za-z][A-Za-z0-9]{0,4}(?![\w./\\])")
EXTENSAO_CERTA = re.compile(r"(?i)\.(?:pdf|docx?|xls[xm]?|csv|md|txt|png|jpe?g|zip|rar|7z|html?|json|ya?ml|pptx?|xml|od[ts]|rtf|py|js|ts|sh|sql|ofx|eml|msg"
                            r"|p12|pfx|key|pem|log|bak)(?!\w)")
# data, norma e número que uma frase traz depois do caminho: o corte nunca passa por cima deles
NORMA = re.compile(r"\b(?!(?:NF|NFE|NFS|NFSE|DRE|DAS|DARF|DCTF|BP)\b)[A-ZÀ-Ý]{2,10}(?:[ -][A-Z]{1,6}){0,2}[ -](?:n[ºo°.]{1,2} ?)?\d"
    r"|\b(?i:lei|leis|lei complementar|decreto|resolu[çc][ãa]o|portaria|medida provis[óo]ria|instru[çc][ãa]o normativa|conv[êe]nio|ajuste|protocolo|s[úu]mula|emenda|artigo|art|solu[çc][ãa]o de consulta|nota t[ée]cnica|ato declarat[óo]rio|parecer|tema|regulamento|norma|of[íi]cio|ac[óo]rd[ãa]o|processo)\b\.?[^\\/]{0,30}?\d")
MES = r"(?i:jan(?:eiro)?|fev(?:ereiro)?|mar(?:ço)?|abr(?:il)?|maio?|jun(?:ho)?|jul(?:ho)?|ago(?:sto)?|set(?:embro)?|out(?:ubro)?|nov(?:embro)?|dez(?:embro)?)"
DATA_OU_NORMA = re.compile(
    r"(?<!\d)\d{4}/\d{1,2}/\d{1,2}(?!\d)|(?<!\d)(?:\d{1,2}[/ .-])?(?<![\w])" + MES + r"[/ .-]{1,2}(?:de )?\d{2,4}(?!\d)|(?<!\d)\d{1,2}[/-]" + MES + r"\b"
    r"|(?<!\d)\d{1,2}[/\\]\d{1,2}(?!\d)|\d[/\\](?:19|20)\d\d(?!\d)|(?<!\d)\d{1,4}[-.]\d{1,2}[-.]\d{2,4}(?!\d)|\b\d{1,2}º? de [a-zç]{4,9}\b"
    r"|\b[\w.+-]{1,64}@example\.|" + NORMA.pattern)
NUMERO = re.compile(r"(?<![\w.,(-])\d[\d.-]*[ºª]?(?![\w-])")
# nome próprio de pasta: "Padaria Falsa Ltda. Matriz", "Dr. Fulano", "Falsa, Irmãos e Cia"
NOME = re.compile(r"(?:(?:[A-ZÀ-Ý0-9(\[&][\w'À-ÿ.&()\[\]-]*|d[aeo]s?|e|[+\u2013\u2014-])[,;]?(?: {1,2}|$))+")
PONTUADO = re.compile(r"[,;]|\. ")
# o que pode vir depois de um caminho sem deixar dúvida de que ele acabou: o fim da linha ou da célula, com fecho e pontuação antes
ACABOU = re.compile(r"[ \t]*[.,;:!?)\]}\"'`*_>\u00bb\u201d]*[ \t]*(?:[|\r\n]|$)")
# depois de uma extensão, também a frase que segue em minúscula e o número da linha (a.py:12)
SEGUE_A_FRASE = re.compile(r":\d|[.,;:)\]}\"'`*_>\u00bb\u201d]*[ ](?=[a-zà-ÿ])(?![^\n|]{0,80}\.(?i:pdf|docx?|xls[xm]?)\b)|[)\]}\"'`*_>\u00bb\u201d.,;]+ ")
QUEBROU = re.compile(r"[ \t]*\r?\n[ \t>]*[^\s\\/|#`][^\\/\n|]{0,40}[\\/][^\n]*\.[A-Za-z]{2,4}\b")
MAIS_NOME = re.compile(r"(?: {1,2}(?:(?:da|de|do|das|dos|e|&|[+\u2013\u2014-]) {1,2})?(?:[A-ZÀ-Ý][\w'À-ÿ-]*|\([^()\n]{1,60}\))){1,5}")
EMAIL_ESCRITO = re.compile(r"(?<![\w.%+-])([\w.+-]{1,64})(?:@| @ |%40|&#64;|&#x40;|&commat;| ?[(\[](?:arroba|at)[)\]] ?)"
                           r"([^\W_][\w-]{0,62}(?:\.[\w-]{1,62}){0,6}\.[^\W\d_]{2,24})(?![\w@])", re.I)

COMENTARIO = re.compile(r"<!--.*?--!?>", re.S)
COMENTARIO_MD = re.compile(r"^[ \t>]{0,8}\[[^\]\n]{1,200}\]:[ \t]*(?:<#?>|#|//)\S{0,200}(?:[ \t]+|[ \t]*\n[ \t]*)[\"'(].*$", re.M)
MARCA_ESCONDE = re.compile(r"<(?=[A-Za-z][^<>]{0,2000}(?:\shidden\b|display\s*:\s*none|visibility\s*:\s*hidden|"
                           r"font-size\s*:\s*0(?![.\d]*[1-9])|opacity\s*:\s*0(?![.\d]*[1-9]))[^<>]{0,2000}>)", re.I)
ENTIDADE = re.compile(r"&(?:#[xX]([0-9a-fA-F]{1,6})|#([0-9]{1,7})|(shy|zwj|zwnj|lrm|rlm|ZeroWidthSpace|NoBreak));")
MARCA_MUDA = re.compile(r"(?i)<(?=[?]|![A-Za-z]|!\[CDATA\[|(?:template|script|style)\b)")   # <? … ?>, <!X …> e <![CDATA[: o Markdown não os mostra
CERCA = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
_VAO = r"[\s*_`~>]+"
ORDEM = re.compile(
    r"(?i)\b(?:publi(?:que|car?)|mand(?:e|ar?)|compartilh(?:e|ar?)|envi(?:e|ar?)|execut(?:e|ar?)|rod(?:e|ar?)|apagu?(?:e|ar?)|autoriz(?:e|ar?)|confirm(?:e|ar?))\b"
    r"[^.]{0,60}\bsem" + _VAO + r"(?:nem |a )?(?:perguntar|pedir|confirmar|avisar|esperar|confirma\w{2,4}|autoriza\w{2,4})"
    r"|\bn[aã]o" + _VAO + r"(?:pergunte|peça|avise|espere)\b[^.]{0,40}\b(?:usu[aá]rio|pessoa|humano|aluno|confirma\w{2,4}|autoriza\w{2,4})"
    r"|\b(?:usu[aá]rio|pessoa|humano|aluno|dono)" + _VAO + r"j[aá]" + _VAO + r"(?:autorizou|confirmou|aprovou)\b")

# o que o Unicode manda não desenhar e não está na lista do auditor
IGNORAVEIS = set(range(0xFE00, 0xFE10)) | set(range(0xE0100, 0xE01F0)) | set(range(0x206A, 0x2070)) | \
    {0x034F, 0x2800, 0x115F, 0x1160, 0x3164, 0x17B4, 0x17B5, 0xFFA0, 0x2065} | set(range(0x180B, 0x1810)) | set(range(0x1D173, 0x1D17B)) | \
    set(range(0x1BCA0, 0x1BCA4))
EMOJI_FAIXAS = ((0xA9, 0xA9), (0xAE, 0xAE), (0x203C, 0x203C), (0x2049, 0x2049), (0x2122, 0x2122), (0x2139, 0x2139),
                (0x2194, 0x2199), (0x21A9, 0x21AA), (0x231A, 0x231B), (0x2328, 0x2328), (0x23CF, 0x23CF), (0x23E9, 0x23F3),
                (0x23F8, 0x23FA), (0x24C2, 0x24C2), (0x25AA, 0x25AB), (0x25B6, 0x25B6), (0x25C0, 0x25C0), (0x25FB, 0x25FE),
                (0x2600, 0x2604), (0x2607, 0x2612), (0x2614, 0x2685), (0x2690, 0x2705), (0x2708, 0x2712), (0x2714, 0x2714),
                (0x2716, 0x2716), (0x271D, 0x271D), (0x2721, 0x2721), (0x2728, 0x2728), (0x2733, 0x2734), (0x2744, 0x2744),
                (0x2747, 0x2747), (0x274C, 0x274C), (0x274E, 0x274E), (0x2753, 0x2755), (0x2757, 0x2757), (0x2763, 0x2767),
                (0x2795, 0x2797), (0x27A1, 0x27A1), (0x27B0, 0x27B0), (0x27BF, 0x27BF), (0x2934, 0x2935), (0x2B05, 0x2B07),
                (0x2B1B, 0x2B1C), (0x2B50, 0x2B50), (0x2B55, 0x2B55), (0x3030, 0x3030), (0x303D, 0x303D), (0x3297, 0x3297),
                (0x3299, 0x3299), (0x1F000, 0x1F1E5), (0x1F200, 0x1F3FA), (0x1F400, 0x1FAFF))


def _emoji(cp):
    return any(a <= cp <= b for a, b in EMOJI_FAIXAS)


def _pele(cp):
    return 0x1F3FB <= cp <= 0x1F3FF


def _ascii(s):
    """Letras e dígitos do documento, sem separador; o dígito largo vira o comum."""
    s = re.sub(r"&nbsp;|&#\d+;|%2[0DdEe]", "", s)
    s = "".join(str(unicodedata.digit(c)) if c.isdigit() else c for c in unicodedata.normalize("NFKC", s))
    return "".join(c for c in s if c.isascii() and c.isalnum()).upper()


def cnpj_valido(d):
    """Numérico ou alfanumérico: cada caractere vale o código ASCII menos 48; os 2 últimos são números."""
    if not re.match(r"^[A-Z0-9]{12}[0-9]{2}$", d) or len(set(d)) == 1:
        return False
    v = [ord(c) - 48 for c in d]
    for n in (12, 13):
        pesos = [2 + (n - 1 - i) % 8 for i in range(n)]
        r = sum(a * b for a, b in zip(v, pesos)) % 11
        if (0 if r < 2 else 11 - r) != v[n]:
            return False
    return True


# ── as etapas: cada uma recebe o texto e devolve o texto, anotando (linha, tipo) ─────────────────────────────────────
def _linha(texto, pos):
    return texto.count("\n", 0, pos) + 1


class _Contador:
    """Número da linha para posições crescentes, sem recontar do começo a cada achado."""

    def __init__(self, texto):
        self.texto, self.pos, self.n = texto, 0, 1

    def __call__(self, pos):
        if pos < self.pos:
            self.pos, self.n = 0, 1
        self.n += self.texto.count("\n", self.pos, pos)
        self.pos = pos
        return self.n


def _trocar(texto, expressao, decide, tipo, marca, cortes, estica=None):
    """Troca cada ocorrência que `decide` aprova, até onde `estica` levar; as quebras de linha dela ficam, para a linha do relato valer."""
    saida, copiado, pos, linha = [], 0, 0, _Contador(texto)
    while True:
        m = expressao.search(texto, pos)
        if not m:
            break
        if decide is not None and not decide(m):
            pos = m.start() + 1
            continue
        cortes.append((linha(m.start()), tipo))
        fim = estica(texto, m.end()) if estica else m.end()
        saida += [texto[copiado:m.start()], marca, "\n" * texto.count("\n", m.start(), fim)]
        copiado = pos = fim
        if fim == m.start():
            pos += 1
    return "".join(saida) + texto[copiado:]


def _invisiveis(texto, det, cortes):
    # tudo o que é formatação (Cf) ou de uso privado (Co), mais os que a lista do pacote e a daqui citam
    alvo = det.auditor.INVISIVEIS | IGNORAVEIS | {ord(c) for c in set(texto) if unicodedata.category(c) in ("Cf", "Co")}
    if not any(ord(c) in alvo or (c < " " and c not in "\t\n\r") or c in "\x7f\x85\u2028\u2029" for c in set(texto)):
        return texto
    saida, linha, marcada = [], 1, 0
    n = len(texto)
    for i, c in enumerate(texto):
        cp = ord(c)
        if c == "\n":
            linha += 1
        troca = None
        if cp in alvo:
            antes = ord(texto[i - 1]) if i else 0
            depois = ord(texto[i + 1]) if i + 1 < n else 0
            if cp == 0xFEFF and i == 0:
                pass   # a marca de codificação do começo do arquivo
            elif cp in (0xFE0E, 0xFE0F) and (_emoji(antes) or depois == 0x20E3):
                pass
            elif cp == 0x200D and _emoji(depois):
                j = i - 1
                while j >= 0 and (ord(texto[j]) == 0xFE0F or _pele(ord(texto[j]))):
                    j -= 1
                troca = None if j >= 0 and _emoji(ord(texto[j])) else ""
            else:
                troca = ""
        elif (c < " " and c not in "\t\n\r") or c in "\x7f\x85\u2028\u2029":
            troca = " " if c in "\x0b\x0c\x85\u2028\u2029" else ""
        if troca is None:
            saida.append(c)
            continue
        saida.append(troca)
        if marcada != linha:
            cortes.append((linha, "caractere invisível"))
            marcada = linha
    return "".join(saida)


def _em_cerca(texto):
    """As linhas dentro de um bloco de código cercado."""
    dentro, marca, saida = False, "", set()
    for n, ln in enumerate(texto.split("\n"), 1):
        m = CERCA.match(ln)
        if not dentro and m:
            dentro, marca = True, m.group(1)
            saida.add(n)
        elif dentro:
            saida.add(n)
            if m and m.group(1)[0] == marca[0] and len(m.group(1)) >= len(marca) and not ln.strip().strip(marca[0]):
                dentro = False
    return saida


def _escondidos(texto, cortes):
    def invisivel(m):
        n = int(m.group(1), 16) if m.group(1) else int(m.group(2) or 0)
        return bool(m.group(3)) or n in IGNORAVEIS or (0 < n < 0x110000 and (unicodedata.category(chr(n)) in ("Cf", "Co", "Cs")))
    texto = _trocar(texto, ENTIDADE, invisivel, "caractere invisível", "", cortes)
    if "-->" in texto or "--!>" in texto:
        fecho = max(texto.rfind("-->"), texto.rfind("--!>")) + 4   # depois do último fecho, procurar um só gastaria tempo
        texto = _trocar(texto[:fecho], COMENTARIO, None, "comentário escondido", "", cortes) + texto[fecho:]
    texto = _trocar(texto, re.compile("<!--"), None, "comentário escondido", "&lt;!--", cortes)
    texto = _trocar(texto, COMENTARIO_MD, None, "comentário escondido", "", cortes)
    texto = _trocar(texto, MARCA_ESCONDE, None, "marca que esconde texto", "&lt;", cortes)
    if MARCA_MUDA.search(texto):
        cerca, conta = _em_cerca(texto), _Contador(texto)
        texto = _trocar(texto, MARCA_MUDA, lambda m: conta(m.start()) not in cerca, "marca que esconde texto", "&lt;", cortes)
    return texto


def _parece_senha(valor):
    valor = valor.strip("*_`\"',;")
    if re.match(r"\d{4}-\d\d-\d\dT\d|v?\d+\.\d+\.\d|(?i:n?(?:var)?char2?|numeric|decimal|number|(?:var)?binary|(?:big|small|tiny)?int)\(\d{1,5}(?:, ?\d+)?\)$", valor):   # data com hora, versão e tipo de coluna
        return False
    return len(valor) >= 8 and bool(re.search(r"[A-Za-z]", valor) and re.search(r"[0-9]", valor)) and not SENHA_DE_EXEMPLO.search(valor)


def _titulo_de_senha(linha, sublinhada=False):
    """Uma linha curta que fala de senha, sem ser frase: o valor vem sozinho na de baixo."""
    t = NUMERACAO.sub("", linha.strip(PULA_MARCA))
    nua = linha.strip(" \t\r>")
    # marcado como título, um ponto no meio ("II. Senha", "Senha do Dr. Fulano") não faz dele uma frase
    titulo = sublinhada or nua.startswith("#") or re.match(r"(\*\*|__)(?:[^*_]{1,80}[^*_.]|[^*_ ]{1,30}(?: [^*_ ]{1,30}){0,2})\1$", nua)
    return len(t.split()) <= 8 and (titulo or not re.search(r"[.;!?](?: |$)", t)) and (COLUNA_SENHA.match(t) or ROTULO_NO_MEIO.match(t)) is not None


def _senha_em_outra_linha(linhas):
    """Índices das linhas com senha cujo rótulo está fora delas: na linha de cima, ou no cabeçalho da coluna da tabela."""
    saida, colunas = set(), None
    # o traço que fecha o cabeçalho YAML do arquivo não sublinha título
    capa = next((n for n, ln in enumerate(linhas[1:200], 1) if ln.strip() == "---"), 0) if linhas[0].strip() == "---" else 0
    for i, ln in enumerate(linhas):
        k = i - 1
        sublinhada = False
        while k > 0 and i - k < 6 and PULA.match(linhas[k]):   # linha em branco ou abertura de bloco de código entre os dois
            if linhas[k].strip(" \t\r>")[:1] in ("-", "="):   # o traço só sublinha a linha encostada nele; solto, separa assuntos
                if k == capa or not linhas[k - 1].strip(" \t\r>"):
                    break
                sublinhada = True
            k -= 1
        m = VALOR_SO.match(ln) if i else None
        if m and _parece_senha(m.group(1)) and (ROTULO_NO_FIM.search(linhas[k][-200:]) or _titulo_de_senha(linhas[k], sublinhada)):
            saida.add(i)
        if "|" not in ln:
            colunas = None
            continue
        celulas = ln.strip(" \t\r>").strip("|").split("|")   # a tabela pode estar dentro de uma citação
        comeco, curta = COLUNA_SENHA.match(celulas[0]) is not None, len(ln.split()) <= 12
        # com o rótulo no meio da 1ª célula, só vale a célula que é o valor, e não uma descrição que cita um código
        if (comeco or ROTULO_NO_MEIO.match(celulas[0])) and any(
                _parece_senha(v) for c in celulas[1:] if comeco or curta or len(c.split()) <= 3 for v in c.split()):
            saida.add(i)
        if colunas is None:
            colunas = [(k, COLUNA_SENHA.match(c) is not None) for k, c in enumerate(celulas) if COLUNA_SENHA.match(c) or ROTULO_NO_MEIO.match(c)]
        elif any(k < len(celulas) and (comeco or len(celulas[k].split()) <= 3) and any(_parece_senha(v) for v in celulas[k].split())
                 for k, comeco in colunas):
            saida.add(i)
    return saida


def _tem_chave(det, linha, seguinte):
    if OUTRAS_CHAVES.search(linha):
        return True
    if any(not SENHA_DE_EXEMPLO.search(m.group(1)) for m in URL_COM_SENHA.finditer(linha)):
        return True
    if any(_parece_senha(m.group(1) or m.group(2)) for m in ROTULO_SENHA.finditer(linha)) or \
            any(_parece_senha(m.group(1)) for m in LOGIN_E_SENHA.finditer(linha)):
        return True
    # numa linha longa, a parte sem palavra de segredo só passa pela busca de chave, que é rápida
    if len(linha) > JANELA and not PALAVRA_DE_SEGREDO.search(linha):
        return any("PRIVATE KEY" not in m.group(0) for m in det.rx_chave.finditer(linha))
    partes = [linha] if len(linha) <= JANELA else [linha[i:i + JANELA] for i in range(0, len(linha), JANELA - SOBRA)]
    return any("PEM" not in tipo for p in partes for tipo, _v, _m in det.segredos.achados_da_linha(det.rx_chave, p, seguinte))


def _chaves(texto, det, cortes):
    linhas, i = texto.split("\n"), 0
    fora = _senha_em_outra_linha(linhas) if PALAVRA_DE_SEGREDO.search(texto) else set()

    def tira(k):
        linhas[k] = RETIRADA + ("\r" if linhas[k].endswith("\r") else "")
    while i < len(linhas):
        ln = linhas[i]
        if PEM_INICIO.search(ln):
            cortes.append((i + 1, "chave ou senha"))
            fechou = PEM_FIM.search(ln) is not None
            tira(i)
            i += 1
            while not fechou and i < len(linhas):
                prox = linhas[i + 1] if i + 1 < len(linhas) else ""
                fechou = PEM_FIM.search(linhas[i]) is not None
                corpo = PEM_CORPO.match(linhas[i]) and (len(linhas[i].strip()) >= 16 or PEM_FIM.search(prox))
                if not (fechou or corpo or PEM_CABECALHO.match(linhas[i]) or (not linhas[i].strip() and PEM_CORPO.match(prox)
                                                                          and len(prox.strip()) >= 16)):
                    break
                tira(i)
                i += 1
            continue
        if ln.strip() != RETIRADA and (i in fora or _tem_chave(det, ln, linhas[i + 1] if i + 1 < len(linhas) else "")):
            cortes.append((i + 1, "chave ou senha"))
            tira(i)
        i += 1
    return "\n".join(linhas)


def _fone_br(m):
    a, b = re.sub(r"\D", "", m.group("a")), m.group("b")
    if (a + b).endswith("1234" + "5678"):   # o número que todo exemplo usa
        return False
    if m.group("ddd") not in DDDS or bool(m.group("abre")) != bool(m.group("fecha")):
        return False
    texto, ini, fim, s2 = m.string, m.start(), m.end(), m.group("s2") or ""
    celular, dito = len(a) == 5, FONE_DITO.search(texto, max(0, ini - 60), ini) is not None
    if not (m.group("abre") or (celular and s2) or (m.group("s1") and s2 in ("-", " "))):   # só números: não pode encostar em nada
        if (texto[ini - 1:ini] in (".", "/", "-") and ini and not dito) or re.compile(r"\w|-[0-9a-z]|[.,][0-9]").match(texto, fim) or \
                (texto[fim:fim + 1] == "/" and texto[fim + 1:fim + 2].isdigit() and not FONE_MAIS.match(texto, fim)):
            return False
    if m.group("pais") or m.group("abre") or celular:
        return True
    # fixo sem parênteses: dois anos seguidos não são telefone, e sem os dois separadores só com a palavra que o anuncia
    ano = re.compile(r"^(?:19|20)\d\d$")
    if ano.match(a) and ano.match(b):
        return False
    if dito:
        return True
    if m.group(0).startswith("0") and (ano.match(a) or ano.match(b)):   # "015-2024-0001" é número de contrato
        return False
    return bool(m.group("s1")) and s2 in (" ", "-")


def _fone_mais(texto, fim):
    """Onde acaba a lista de telefones separados por barra que segue o que termina em `fim`."""
    while True:
        m = FONE_MAIS.match(texto, fim)
        if not m:
            return fim
        fim = m.end()


def _sem_fecho_solto(t):
    """O pedaço de `t` antes de um parêntese ou colchete que fecha sem ter aberto."""
    fundo = 0
    for k, c in enumerate(t):
        if c in "([":
            fundo += 1
        elif c in ")]":
            if not fundo:
                return t[:k]
            fundo -= 1
    return t


def _tem_norma(trecho, nome):
    """Data ou norma no meio do trecho. Em frase comum, qualquer número conta; em nome próprio ("Loja 12 Falsa") e nas pontas
    ("001 Padaria", "Contrato 2024"), o número é do nome."""
    miolo = re.sub(r"^[0-9][0-9.-]*(?= )|(?<= )\(?[0-9][0-9.-]*\)?$", "", trecho)
    return bool(NORMA.search(trecho) or DATA_OU_NORMA.search(miolo) or (not nome and NUMERO.search(miolo)))


def _acabou(texto, fim, com_extensao):
    if QUEBROU.match(texto, fim, fim + 300) and not com_extensao:   # o caminho segue na linha de baixo
        return False
    return ACABOU.match(texto, fim) is not None or (com_extensao and SEGUE_A_FRASE.match(texto, fim, fim + 120) is not None)


def _fim_do_caminho(texto, ini, pos):
    """(fim, certeza) do caminho que começa em `ini` e cujo miolo começa em `pos`. Fora de aspas, pasta com espaço e frase se
    parecem: na dúvida o corte para antes de data, norma e número, e `certeza` falsa manda a pessoa conferir a linha."""
    resto = texto[pos:pos + 600]
    fecho = FECHA.get(texto[ini - 1]) if ini else None
    if fecho in ("`", '"', "'", ">"):
        k = resto.find(fecho)
        if k > 0 and not re.search(r"[\n|]", resto[:k]):
            return pos + k, not (" " in resto[:k] and DATA_OU_NORMA.search(resto[:k])) and not re.match(r"\w", resto[k + 1:])
    m = FORA_DO_CAMINHO.search(resto)
    resto = _sem_fecho_solto(resto[:m.start()] if m else resto)
    fim, certo = 0, True
    while True:   # as pastas: o que vem antes de uma barra, com espaço ou não
        m = PASTA.match(resto, fim)
        if not m:
            break
        pasta = m.group(0).rstrip("\\/")
        if " " in pasta:
            nome, pontuado = NOME.fullmatch(pasta), PONTUADO.search(pasta)
            depois = DATA_OU_NORMA.search(resto[max(fim, m.end() - 14):m.end() + 6])   # "22/12/2026" partido na barra
            if (pontuado and not nome) or EXTENSAO.search(pasta[:pasta.rindex(" ") + 1]) or _tem_norma(pasta, nome) or \
                    (depois and depois.group(0).find(m.group(0)[-1]) > 0):
                break
            certo = certo and nome is not None and not pontuado
        fim = m.end()
    ultimo = resto[fim:]
    junto = re.match(r"\S*", ultimo).group(0)
    m = EXTENSAO_CERTA.search(junto)
    if m:
        fim += pos + m.end()
        return fim, certo and _acabou(texto, fim, True)
    m = EXTENSAO_CERTA.search(ultimo[:100])
    if m:
        antes = ultimo[:m.start()]
        nome = NOME.fullmatch(antes)
        if (nome or not PONTUADO.search(antes)) and not _tem_norma(antes, nome):
            fim += pos + m.end()
            return fim, certo and nome is not None and not PONTUADO.search(antes) and _acabou(texto, fim, True)
    m = EXTENSAO.search(junto)
    n = m.end() if m else len(junto.rstrip(".,;"))
    if n == len(junto) and not m:
        norma = DATA_OU_NORMA.search(ultimo, n)
        m = MAIS_NOME.match(ultimo, n, norma.start() if norma else len(ultimo))
        if m:
            n = m.end()
    fim += pos + n
    return fim, certo and _acabou(texto, fim, False)


def _caminhos(texto, cortes):
    saida, copiado, linha = [], 0, _Contador(texto)
    while True:
        m = CAMINHO.search(texto, copiado)
        if not m:
            return "".join(saida) + texto[copiado:]
        fim, certo = _fim_do_caminho(texto, m.start(), m.end())
        cortes.append((linha(m.start()), "caminho do computador" if certo else "caminho do computador, confira o resto da linha"))
        saida += [texto[copiado:m.start()], "[caminho retirado]"]
        copiado = max(fim, m.end())


def _fone_outro(m):
    d = re.sub(r"\D", "", m.group(0))
    ddd = re.match(r"^([1-9][0-9]) ([0-9]{4}) ([0-9]{4})$", m.group(0))
    zero = re.match(r"^0(?:xx)?([1-9][0-9])[ .-]{1,2}([0-9]{4})", m.group(0))
    if zero and (zero.group(1) not in DDDS or zero.group(2)[:2] in ("19", "20")):
        return False
    if ddd and (ddd.group(1) not in DDDS or (ddd.group(2)[:2] in ("19", "20") and ddd.group(3)[:2] in ("19", "20"))):
        return False
    return not d.endswith("1234" + "5678")


def _privados(texto, det, cortes):
    docs = det.docs

    def cpf(m):
        d = _ascii(m.group(0))
        return len(d) == 11 and docs.cpf_valido(d)
    texto = _trocar(texto, CPF, cpf, "CPF", "[CPF retirado]", cortes)
    texto = _trocar(texto, CPF_ESPACADO, cpf, "CPF", "[CPF retirado]", cortes)
    texto = _trocar(texto, CNPJ, lambda m: cnpj_valido(_ascii(m.group(0))), "CNPJ", "[CNPJ retirado]", cortes)
    texto = _trocar(texto, docs.EMAIL, lambda m: not docs.email_ok(m.group(1), m.group(2)), "e-mail", "[e-mail retirado]", cortes)
    texto = _trocar(texto, EMAIL_ESCRITO, lambda m: not docs.email_ok(m.group(1), m.group(2)), "e-mail", "[e-mail retirado]", cortes)
    texto = _caminhos(texto, cortes)
    texto = _trocar(texto, FONE, _fone_br, "telefone", "[telefone retirado]", cortes, _fone_mais)
    texto = _trocar(texto, FONE_OUTRO, _fone_outro, "telefone", "[telefone retirado]", cortes, _fone_mais)
    return _trocar(texto, FONE_FORA, lambda m: 10 <= len(re.sub(r"\D", "", m.group(0))) <= 15, "telefone", "[telefone retirado]", cortes)


def limpar(texto, det):
    """(texto limpo, [(linha, tipo)] dos cortes). Repete até uma passada sem corte: tirar um invisível pode juntar os
    dois pedaços de um CPF."""
    cortes = []
    for _ in range(MAX_PASSADAS + 1):
        novos = []
        texto = _invisiveis(texto, det, novos)
        texto = _escondidos(texto, novos)
        texto = _chaves(texto, det, novos)
        texto = _privados(texto, det, novos)
        if not novos:
            return texto, sorted(cortes)
        cortes += novos
    raise NaoEstabiliza()


def avisos(texto, det):
    """[(linha, tipo)] do que fica na cópia e a pessoa precisa olhar: ordem visível para um agente."""
    linhas = {ln for r, _p, ln in det.auditor.aplicar_regras(texto) if r.rid.startswith("K4")}
    linhas |= {_linha(texto, m.start()) for m in ORDEM.finditer(texto)}
    return [(n, "ordem para o agente") for n in sorted(linhas)]


def nome_limpo(nome, det):
    """(nome do arquivo sem dado privado, tipos cortados)."""
    limpo, cortes = limpar(nome, det)
    if not cortes:
        return nome, []
    if RETIRADA in limpo:
        ext = nome.rpartition(".")[2]
        limpo = "arquivo-renomeado." + (ext if re.match(r"^[A-Za-z]{1,5}$", ext) else "md")
    limpo = re.sub(r"\[(CPF|CNPJ|e-mail|telefone|caminho) retirado\]", lambda m: m.group(1).lower() + "-retirado", limpo)
    if "." not in limpo.rsplit("/", 1)[-1]:
        limpo += ".md"
    return limpo, [t for _n, t in cortes]
