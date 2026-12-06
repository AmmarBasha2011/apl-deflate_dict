"""مولّد تلقائياً — مكتبة deflate_dict لـ APL.

مكتبة deflate_dict للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية deflate_dict، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEFLATE_DICT_FUNCS = {
    "ديفلات_قاموس_هل_ليف_هل_ليف": "deflate_dict.is_leaf.is_leaf",
    "ديفلات_قاموس_وتيلس_قائمة_ينكودينج_ديكود_قائمة": "deflate_dict.utils.list_encoding.decode_list",
    "ديفلات_قاموس_وتيلس_قائمة_ينكودينج_هل_قائمة_فهرس": "deflate_dict.utils.list_encoding.is_list_index",
    "ديفلات_قاموس_وتيلس_قائمة_ينكودينج_هل_ينكوديد_قائمة": "deflate_dict.utils.list_encoding.is_encoded_list",
    "ديفلات_قاموس_وتيلس_قائمة_ينكودينج_ينكود_قائمة": "deflate_dict.utils.list_encoding.encode_list",
    "ديفلات_قاموس_وتيلس_نوع_ينكودينج_نوع_ديكود": "deflate_dict.utils.type_encoding.type_decode",
    "ديفلات_قاموس_وتيلس_نوع_ينكودينج_نوع_ينكود": "deflate_dict.utils.type_encoding.type_encode",
}

DEFLATE_DICT_CONSTS = {
}

IMPORT_MODULES = ['deflate_dict', 'deflate_dict.deflate', 'deflate_dict.inflate', 'deflate_dict.is_leaf', 'deflate_dict.utils.is_iterable', 'deflate_dict.utils.list_encoding', 'deflate_dict.utils.type_encoding']
IMPORT_CHECK = r"(?<![\w.])(?:deflate_dict)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEFLATE_DICT_HELP = [
    "# deflate_dict - مكتبة deflate_dict للغة APL",
]

_DEFLATE_DICT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _deflate_dict_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEFLATE_DICT_CONSTS:
        return DEFLATE_DICT_CONSTS[word]
    if word in DEFLATE_DICT_FUNCS:
        return DEFLATE_DICT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEFLATE_DICT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEFLATE_DICT_TOKEN.sub(_deflate_dict_replace, text)
