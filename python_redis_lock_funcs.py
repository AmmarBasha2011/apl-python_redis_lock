"""مولّد تلقائياً — مكتبة python_redis_lock لـ APL.

مكتبة redis_lock للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redis_lock، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_REDIS_LOCK_FUNCS = {
    "ريديس_قفل_الريدي_اكويريد": "redis_lock.AlreadyAcquired",
    "ريديس_قفل_الريدي_ستارتيد": "redis_lock.AlreadyStarted",
    "ريديس_قفل_ريسيت_كل": "redis_lock.reset_all",
    "ريديس_قفل_قفل": "redis_lock.Lock",
    "ريديس_قفل_قفل_اكوير": "redis_lock.Lock.acquire",
    "ريديس_قفل_قفل_جلب_ونير_يد": "redis_lock.Lock.get_owner_id",
    "ريديس_قفل_قفل_ريجيستير_سكريبتس": "redis_lock.Lock.register_scripts",
    "ريديس_قفل_قفل_ريسيت": "redis_lock.Lock.reset",
    "ريديس_قفل_قفل_ريليس": "redis_lock.Lock.release",
    "ريديس_قفل_قفل_لوكيد": "redis_lock.Lock.locked",
    "ريديس_قفل_قفل_مدّد": "redis_lock.Lock.extend",
    "ريديس_قفل_مهلة_تو_لارج": "redis_lock.TimeoutTooLarge",
    "ريديس_قفل_مهلة_نوت_وسابل": "redis_lock.TimeoutNotUsable",
    "ريديس_قفل_نوت_اكويريد": "redis_lock.NotAcquired",
    "ريديس_قفل_نوت_يكسبيرابل": "redis_lock.NotExpirable",
    "ريديس_قفل_ينفاليد_مهلة": "redis_lock.InvalidTimeout",
}

PYTHON_REDIS_LOCK_CONSTS = {
    "ريديس_قفل_RESET_ALL_سكريبت": "redis_lock.RESET_ALL_SCRIPT",
    "ريديس_قفل_RESET_سكريبت": "redis_lock.RESET_SCRIPT",
    "ريديس_قفل_مدّد_سكريبت": "redis_lock.EXTEND_SCRIPT",
    "ريديس_قفل_ونلوك_سكريبت": "redis_lock.UNLOCK_SCRIPT",
}

IMPORT_MODULES = ['redis_lock']
IMPORT_CHECK = r"(?<![\w.])(?:redis_lock)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_REDIS_LOCK_HELP = [
    "# python_redis_lock - مكتبة redis_lock للغة APL",
]

_PYTHON_REDIS_LOCK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_redis_lock_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_REDIS_LOCK_CONSTS:
        return PYTHON_REDIS_LOCK_CONSTS[word]
    if word in PYTHON_REDIS_LOCK_FUNCS:
        return PYTHON_REDIS_LOCK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_REDIS_LOCK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_REDIS_LOCK_TOKEN.sub(_python_redis_lock_replace, text)
