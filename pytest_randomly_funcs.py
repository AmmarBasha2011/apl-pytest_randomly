"""مولّد تلقائياً — مكتبة pytest_randomly لـ APL.

مكتبة pytest_randomly للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_randomly، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_RANDOMLY_FUNCS = {
    "بيتيست_راندوملي_بيتيست_ادوبتيون": "pytest_randomly.pytest_addoption",
    "بيتيست_راندوملي_بيتيست_رونتيست_استدعاء": "pytest_randomly.pytest_runtest_call",
    "بيتيست_راندوملي_بيتيست_رونتيست_تيردون": "pytest_randomly.pytest_runtest_teardown",
    "بيتيست_راندوملي_بيتيست_رونتيست_سيتوب": "pytest_randomly.pytest_runtest_setup",
    "بيتيست_راندوملي_بيتيست_ريبورت_هيدير": "pytest_randomly.pytest_report_header",
    "بيتيست_راندوملي_بيتيست_سيسيونستارت": "pytest_randomly.pytest_sessionstart",
    "بيتيست_راندوملي_بيتيست_كوليكتيون_موديفيتيمس": "pytest_randomly.pytest_collection_modifyitems",
    "بيتيست_راندوملي_بيتيست_كونفيجور": "pytest_randomly.pytest_configure",
    "بيتيست_راندوملي_ريدوك_قائمة_من_ليستس": "pytest_randomly.reduce_list_of_lists",
    "بيتيست_راندوملي_سيد_نوع": "pytest_randomly.seed_type",
    "بيتيست_راندوملي_كسديست_هوكس": "pytest_randomly.XdistHooks",
    "بيتيست_راندوملي_كسديست_هوكس_بيتيست_كونفيجور_نود": "pytest_randomly.XdistHooks.pytest_configure_node",
    "بيتيست_راندوملي_ماك_سيد": "pytest_randomly.make_seed",
}

PYTEST_RANDOMLY_CONSTS = {
}

IMPORT_MODULES = ['pytest_randomly']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_randomly)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_RANDOMLY_HELP = [
    "# pytest_randomly - مكتبة pytest_randomly للغة APL",
]

_PYTEST_RANDOMLY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_randomly_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_RANDOMLY_CONSTS:
        return PYTEST_RANDOMLY_CONSTS[word]
    if word in PYTEST_RANDOMLY_FUNCS:
        return PYTEST_RANDOMLY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_RANDOMLY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_RANDOMLY_TOKEN.sub(_pytest_randomly_replace, text)
