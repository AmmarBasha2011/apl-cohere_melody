"""مولّد تلقائياً — مكتبة cohere_melody لـ APL.

مكتبة cohere_melody للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cohere_melody، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COHERE_MELODY_FUNCS = {
    "كوهير_ميلودي_كوهير_ميلودي_بارس_ترونكاتيد_فيسيون_جينيراتيون": "cohere_melody.cohere_melody.parse_truncated_vision_generation",
    "كوهير_ميلودي_كوهير_ميلودي_بارس_فيسيون_جينيراتيون": "cohere_melody.cohere_melody.parse_vision_generation",
    "كوهير_ميلودي_كوهير_ميلودي_ريندير_كمد_3": "cohere_melody.cohere_melody.render_cmd3",
    "كوهير_ميلودي_كوهير_ميلودي_ريندير_كمد_4": "cohere_melody.cohere_melody.render_cmd4",
    "كوهير_ميلودي_كوهير_ميلودي_ريندير_كمد_5": "cohere_melody.cohere_melody.render_cmd5",
}

COHERE_MELODY_CONSTS = {
}

IMPORT_MODULES = ['cohere_melody', 'cohere_melody.cohere_melody']
IMPORT_CHECK = r"(?<![\w.])(?:cohere_melody)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COHERE_MELODY_HELP = [
    "# cohere_melody - مكتبة cohere_melody للغة APL",
]

_COHERE_MELODY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cohere_melody_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COHERE_MELODY_CONSTS:
        return COHERE_MELODY_CONSTS[word]
    if word in COHERE_MELODY_FUNCS:
        return COHERE_MELODY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COHERE_MELODY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COHERE_MELODY_TOKEN.sub(_cohere_melody_replace, text)
