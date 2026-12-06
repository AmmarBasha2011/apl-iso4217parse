"""مولّد تلقائياً — مكتبة iso4217parse لـ APL.

مكتبة iso4217parse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iso4217parse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ISO4217PARSE_FUNCS = {
    "يسو_4217_بارس_بارس": "iso4217parse.parse",
    "يسو_4217_بارس_بيانات": "iso4217parse.Data",
    "يسو_4217_بارس_حسب_الفا_3": "iso4217parse.by_alpha3",
    "يسو_4217_بارس_حسب_سيمبول": "iso4217parse.by_symbol",
    "يسو_4217_بارس_حسب_سيمبول_طابق": "iso4217parse.by_symbol_match",
    "يسو_4217_بارس_حسب_كاونتري": "iso4217parse.by_country",
    "يسو_4217_بارس_حسب_كود_نوم": "iso4217parse.by_code_num",
    "يسو_4217_بارس_كورينسي": "iso4217parse.Currency",
}

ISO4217PARSE_CONSTS = {
}

IMPORT_MODULES = ['iso4217parse']
IMPORT_CHECK = r"(?<![\w.])(?:iso4217parse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ISO4217PARSE_HELP = [
    "# iso4217parse - مكتبة iso4217parse للغة APL",
]

_ISO4217PARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iso4217parse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ISO4217PARSE_CONSTS:
        return ISO4217PARSE_CONSTS[word]
    if word in ISO4217PARSE_FUNCS:
        return ISO4217PARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ISO4217PARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ISO4217PARSE_TOKEN.sub(_iso4217parse_replace, text)
