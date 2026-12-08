"""مولّد تلقائياً — مكتبة flake8_tidy_imports لـ APL.

مكتبة flake8_tidy_imports للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_tidy_imports، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_TIDY_IMPORTS_FUNCS = {
    "فلاك_8_تيدي_يمبورتس_يمبورت_تشيكير": "flake8_tidy_imports.ImportChecker",
    "فلاك_8_تيدي_يمبورتس_يمبورت_تشيكير_أضف_خيارات": "flake8_tidy_imports.ImportChecker.add_options",
    "فلاك_8_تيدي_يمبورتس_يمبورت_تشيكير_بارس_خيارات": "flake8_tidy_imports.ImportChecker.parse_options",
    "فلاك_8_تيدي_يمبورتس_يمبورت_تشيكير_رول_I250": "flake8_tidy_imports.ImportChecker.rule_I250",
    "فلاك_8_تيدي_يمبورتس_يمبورت_تشيكير_رول_I251": "flake8_tidy_imports.ImportChecker.rule_I251",
    "فلاك_8_تيدي_يمبورتس_يمبورت_تشيكير_رول_I252": "flake8_tidy_imports.ImportChecker.rule_I252",
    "فلاك_8_تيدي_يمبورتس_يمبورت_تشيكير_شغّل": "flake8_tidy_imports.ImportChecker.run",
    "فلاك_8_تيدي_يمبورتس_يمبورت_تشيكير_كومبيل_ونستروكتوريد_جلوب": "flake8_tidy_imports.ImportChecker.compile_unstructured_glob",
}

FLAKE8_TIDY_IMPORTS_CONSTS = {
}

IMPORT_MODULES = ['flake8_tidy_imports']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_tidy_imports)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_TIDY_IMPORTS_HELP = [
    "# flake8_tidy_imports - مكتبة flake8_tidy_imports للغة APL",
]

_FLAKE8_TIDY_IMPORTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_tidy_imports_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_TIDY_IMPORTS_CONSTS:
        return FLAKE8_TIDY_IMPORTS_CONSTS[word]
    if word in FLAKE8_TIDY_IMPORTS_FUNCS:
        return FLAKE8_TIDY_IMPORTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_TIDY_IMPORTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_TIDY_IMPORTS_TOKEN.sub(_flake8_tidy_imports_replace, text)
