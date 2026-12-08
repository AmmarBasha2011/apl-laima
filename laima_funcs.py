"""مولّد تلقائياً — مكتبة laima لـ APL.

مكتبة laima للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية laima، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAIMA_FUNCS = {
    "ليما_كور_ريجيستير_ديسكوفير": "laima.core.register.discover",
    "ليما_كور_ريجيستير_ريجيستيريد": "laima.core.register.registered",
    "ليما_كور_فونكتيونس_جلب_تاجس": "laima.core.functions.get_tags",
    "ليما_كور_فونكتيونس_جلب_ليفيسبان": "laima.core.functions.get_lifespan",
    "ليما_كور_فونكتيونس_ريسيت_سينجليتون": "laima.core.functions.reset_singleton",
    "ليما_كور_كونتيكست_كونتيكست": "laima.core.context.Context",
    "ليما_كور_كونتيكست_كونتيكست_2": "laima.core.context.context",
    "ليما_كور_كونتيكست_كونتيكست_أغلق": "laima.core.context.Context.close",
    "ليما_كور_كونتيكست_كونتيكست_اكلوس": "laima.core.context.Context.aclose",
    "ليما_كور_كونتيكست_كونتيكست_ماناجير": "laima.core.context.ContextManager",
    "ليما_كور_ليفيسبانس_ترانسينت": "laima.core.lifespans.transient",
    "ليما_كور_ليفيسبانس_سكوبيد": "laima.core.lifespans.scoped",
    "ليما_كور_ليفيسبانس_سينجليتون": "laima.core.lifespans.singleton",
    "ليما_وتيلس_قفل_قفل": "laima.utils.lock.Lock",
    "ليما_وتيلس_قفل_قفل_اريليس": "laima.utils.lock.Lock.arelease",
    "ليما_وتيلس_قفل_قفل_اكوير": "laima.utils.lock.Lock.aacquire",
    "ليما_وتيلس_قفل_قفل_اكوير_2": "laima.utils.lock.Lock.acquire",
    "ليما_وتيلس_قفل_قفل_ريليس": "laima.utils.lock.Lock.release",
    "ليما_وتيلس_وبجيكت_بيانات": "laima.utils.object.Data",
    "ليما_وتيلس_وبجيكت_بيانات_أغلق": "laima.utils.object.Data.close",
    "ليما_وتيلس_وبجيكت_بيانات_اكلوس": "laima.utils.object.Data.aclose",
    "ليما_وتيلس_وبجيكت_ترانسينت_بيانات": "laima.utils.object.TransientData",
    "ليما_وتيلس_وبجيكت_ترانسينت_بيانات_أغلق": "laima.utils.object.TransientData.close",
    "ليما_وتيلس_وبجيكت_ترانسينت_بيانات_ألحق": "laima.utils.object.TransientData.append",
    "ليما_وتيلس_وبجيكت_ترانسينت_بيانات_اكلوس": "laima.utils.object.TransientData.aclose",
    "ليما_وتيلس_وبجيكت_سكوبيد_بيانات": "laima.utils.object.ScopedData",
    "ليما_وتيلس_وبجيكت_سكوبيد_بيانات_أغلق": "laima.utils.object.ScopedData.close",
    "ليما_وتيلس_وبجيكت_سكوبيد_بيانات_اكلوس": "laima.utils.object.ScopedData.aclose",
    "ليما_وتيلس_وبجيكت_وبجيكت": "laima.utils.object.Object",
    "ليما_وتيلس_وبجيكت_وبجيكت_أغلق": "laima.utils.object.Object.close",
    "ليما_وتيلس_وبجيكت_وبجيكت_إنشاء": "laima.utils.object.Object.create",
    "ليما_وتيلس_وبجيكت_وبجيكت_اكريت": "laima.utils.object.Object.acreate",
    "ليما_وتيلس_وبجيكت_وبجيكت_اكلوس": "laima.utils.object.Object.aclose",
    "ليما_وتيلس_وبجيكت_وبجيكت_جلب": "laima.utils.object.Object.get",
    "ليما_وتيلس_يمبتي_يمبتي": "laima.utils.empty.Empty",
    "ليما_يكسيبتيونس_ليما_اسينك_خطأ": "laima.exceptions.LaimaAsyncError",
    "ليما_يكسيبتيونس_ليما_خطأ": "laima.exceptions.LaimaError",
    "ليما_يكسيبتيونس_ليما_نوع_خطأ": "laima.exceptions.LaimaTypeError",
}

LAIMA_CONSTS = {
}

IMPORT_MODULES = ['laima', 'laima.core.context', 'laima.core.functions', 'laima.core.lifespans', 'laima.core.register', 'laima.exceptions', 'laima.utils.empty', 'laima.utils.lock', 'laima.utils.object']
IMPORT_CHECK = r"(?<![\w.])(?:laima)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAIMA_HELP = [
    "# laima - مكتبة laima للغة APL",
]

_LAIMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _laima_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAIMA_CONSTS:
        return LAIMA_CONSTS[word]
    if word in LAIMA_FUNCS:
        return LAIMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAIMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAIMA_TOKEN.sub(_laima_replace, text)
