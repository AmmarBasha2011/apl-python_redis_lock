Last updated: 2026-12-04

# مكتبة python_redis_lock للغة APL

مكتبة redis_lock للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `redis_lock`.

## التثبيت

```
عمار مكتبة تحميل python_redis_lock
```

أو من داخل مشروعك:

```apl
استورد redis_lock
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `redis_lock`، فلازم تكون متسطبة:

```
pip install python-redis-lock
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 16، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريديس_قفل_الريدي_اكويريد` | `redis_lock.AlreadyAcquired` | دالة |
| `ريديس_قفل_الريدي_ستارتيد` | `redis_lock.AlreadyStarted` | دالة |
| `ريديس_قفل_ريسيت_كل` | `redis_lock.reset_all` | دالة |
| `ريديس_قفل_قفل` | `redis_lock.Lock` | دالة |
| `ريديس_قفل_قفل_اكوير` | `redis_lock.Lock.acquire` | دالة |
| `ريديس_قفل_قفل_جلب_ونير_يد` | `redis_lock.Lock.get_owner_id` | دالة |
| `ريديس_قفل_قفل_ريجيستير_سكريبتس` | `redis_lock.Lock.register_scripts` | دالة |
| `ريديس_قفل_قفل_ريسيت` | `redis_lock.Lock.reset` | دالة |
| `ريديس_قفل_قفل_ريليس` | `redis_lock.Lock.release` | دالة |
| `ريديس_قفل_قفل_لوكيد` | `redis_lock.Lock.locked` | دالة |
| `ريديس_قفل_قفل_مدّد` | `redis_lock.Lock.extend` | دالة |
| `ريديس_قفل_مهلة_تو_لارج` | `redis_lock.TimeoutTooLarge` | دالة |
| `ريديس_قفل_مهلة_نوت_وسابل` | `redis_lock.TimeoutNotUsable` | دالة |
| `ريديس_قفل_نوت_اكويريد` | `redis_lock.NotAcquired` | دالة |
| `ريديس_قفل_نوت_يكسبيرابل` | `redis_lock.NotExpirable` | دالة |
| `ريديس_قفل_ينفاليد_مهلة` | `redis_lock.InvalidTimeout` | دالة |
| `ريديس_قفل_RESET_ALL_سكريبت` | `redis_lock.RESET_ALL_SCRIPT` | ثابت |
| `ريديس_قفل_RESET_سكريبت` | `redis_lock.RESET_SCRIPT` | ثابت |
| `ريديس_قفل_مدّد_سكريبت` | `redis_lock.EXTEND_SCRIPT` | ثابت |
| `ريديس_قفل_ونلوك_سكريبت` | `redis_lock.UNLOCK_SCRIPT` | ثابت |
