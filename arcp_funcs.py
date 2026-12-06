"""مولّد تلقائياً — مكتبة arcp لـ APL.

مكتبة arcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARCP_FUNCS = {
    "اركب_بارس_ARCP_بارس_نتيجة": "arcp.parse.ARCPParseResult",
    "اركب_بارس_ARCP_بارس_نتيجة_ني_وري": "arcp.parse.ARCPParseResult.ni_uri",
    "اركب_بارس_ARCP_بارس_نتيجة_ني_ويل_كنون": "arcp.parse.ARCPParseResult.ni_well_known",
    "اركب_بارس_ARCP_بارس_نتيجة_نيه_وري": "arcp.parse.ARCPParseResult.nih_uri",
    "اركب_بارس_بارس_اركب": "arcp.parse.parse_arcp",
    "اركب_بارس_هل_اركب_وري": "arcp.parse.is_arcp_uri",
    "اركب_بارس_ورلبارس": "arcp.parse.urlparse",
    "اركب_جينيرات_اركب_اسم": "arcp.generate.arcp_name",
    "اركب_جينيرات_اركب_عشوائي": "arcp.generate.arcp_random",
    "اركب_جينيرات_اركب_لوكاتيون": "arcp.generate.arcp_location",
    "اركب_جينيرات_اركب_هاش": "arcp.generate.arcp_hash",
    "اركب_جينيرات_اركب_ويد": "arcp.generate.arcp_uuid",
}

ARCP_CONSTS = {
    "اركب_ARCP": "arcp.ARCP",
    "اركب_NI": "arcp.NI",
    "اركب_NIH": "arcp.NIH",
    "اركب_بارس_ستشيم": "arcp.parse.SCHEME",
    "اركب_جينيرات_ستشيم": "arcp.generate.SCHEME",
}

IMPORT_MODULES = ['arcp', 'arcp.generate', 'arcp.parse']
IMPORT_CHECK = r"(?<![\w.])(?:arcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARCP_HELP = [
    "# arcp - مكتبة arcp للغة APL",
]

_ARCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARCP_CONSTS:
        return ARCP_CONSTS[word]
    if word in ARCP_FUNCS:
        return ARCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARCP_TOKEN.sub(_arcp_replace, text)
