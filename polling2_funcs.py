"""مولّد تلقائياً — مكتبة polling2 لـ APL.

مكتبة polling2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية polling2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POLLING2_FUNCS = {
    "بولينج_2_أقصى_استدعاء_استثناء": "polling2.MaxCallException",
    "بولينج_2_بول": "polling2.poll",
    "بولينج_2_بول_مزخرف": "polling2.poll_decorator",
    "بولينج_2_بولينج_استثناء": "polling2.PollingException",
    "بولينج_2_ستيب_كونستانت": "polling2.step_constant",
    "بولينج_2_ستيب_لينير_داوبل": "polling2.step_linear_double",
    "بولينج_2_سجل_قيمة": "polling2.log_value",
    "بولينج_2_مهلة_استثناء": "polling2.TimeoutException",
    "بولينج_2_هل_تروثي": "polling2.is_truthy",
    "بولينج_2_هل_قيمة": "polling2.is_value",
}

POLLING2_CONSTS = {
}

IMPORT_MODULES = ['polling2']
IMPORT_CHECK = r"(?<![\w.])(?:polling2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POLLING2_HELP = [
    "# polling2 - مكتبة polling2 للغة APL",
]

_POLLING2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _polling2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POLLING2_CONSTS:
        return POLLING2_CONSTS[word]
    if word in POLLING2_FUNCS:
        return POLLING2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POLLING2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POLLING2_TOKEN.sub(_polling2_replace, text)
