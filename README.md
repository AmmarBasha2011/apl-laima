Last updated: 2026-12-08

# مكتبة laima للغة APL

مكتبة laima للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `laima`.

## التثبيت

```
عمار مكتبة تحميل laima
```

أو من داخل مشروعك:

```apl
استورد laima
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `laima`، فلازم تكون متسطبة:

```
pip install laima
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 38، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليما_كور_ريجيستير_ديسكوفير` | `laima.core.register.discover` | دالة |
| `ليما_كور_ريجيستير_ريجيستيريد` | `laima.core.register.registered` | دالة |
| `ليما_كور_فونكتيونس_جلب_تاجس` | `laima.core.functions.get_tags` | دالة |
| `ليما_كور_فونكتيونس_جلب_ليفيسبان` | `laima.core.functions.get_lifespan` | دالة |
| `ليما_كور_فونكتيونس_ريسيت_سينجليتون` | `laima.core.functions.reset_singleton` | دالة |
| `ليما_كور_كونتيكست_كونتيكست` | `laima.core.context.Context` | دالة |
| `ليما_كور_كونتيكست_كونتيكست_2` | `laima.core.context.context` | دالة |
| `ليما_كور_كونتيكست_كونتيكست_أغلق` | `laima.core.context.Context.close` | دالة |
| `ليما_كور_كونتيكست_كونتيكست_اكلوس` | `laima.core.context.Context.aclose` | دالة |
| `ليما_كور_كونتيكست_كونتيكست_ماناجير` | `laima.core.context.ContextManager` | دالة |
| `ليما_كور_ليفيسبانس_ترانسينت` | `laima.core.lifespans.transient` | دالة |
| `ليما_كور_ليفيسبانس_سكوبيد` | `laima.core.lifespans.scoped` | دالة |
| `ليما_كور_ليفيسبانس_سينجليتون` | `laima.core.lifespans.singleton` | دالة |
| `ليما_وتيلس_قفل_قفل` | `laima.utils.lock.Lock` | دالة |
| `ليما_وتيلس_قفل_قفل_اريليس` | `laima.utils.lock.Lock.arelease` | دالة |
| `ليما_وتيلس_قفل_قفل_اكوير` | `laima.utils.lock.Lock.aacquire` | دالة |
| `ليما_وتيلس_قفل_قفل_اكوير_2` | `laima.utils.lock.Lock.acquire` | دالة |
| `ليما_وتيلس_قفل_قفل_ريليس` | `laima.utils.lock.Lock.release` | دالة |
| `ليما_وتيلس_وبجيكت_بيانات` | `laima.utils.object.Data` | دالة |
| `ليما_وتيلس_وبجيكت_بيانات_أغلق` | `laima.utils.object.Data.close` | دالة |
| `ليما_وتيلس_وبجيكت_بيانات_اكلوس` | `laima.utils.object.Data.aclose` | دالة |
| `ليما_وتيلس_وبجيكت_ترانسينت_بيانات` | `laima.utils.object.TransientData` | دالة |
| `ليما_وتيلس_وبجيكت_ترانسينت_بيانات_أغلق` | `laima.utils.object.TransientData.close` | دالة |
| `ليما_وتيلس_وبجيكت_ترانسينت_بيانات_ألحق` | `laima.utils.object.TransientData.append` | دالة |
| `ليما_وتيلس_وبجيكت_ترانسينت_بيانات_اكلوس` | `laima.utils.object.TransientData.aclose` | دالة |
| `ليما_وتيلس_وبجيكت_سكوبيد_بيانات` | `laima.utils.object.ScopedData` | دالة |
| `ليما_وتيلس_وبجيكت_سكوبيد_بيانات_أغلق` | `laima.utils.object.ScopedData.close` | دالة |
| `ليما_وتيلس_وبجيكت_سكوبيد_بيانات_اكلوس` | `laima.utils.object.ScopedData.aclose` | دالة |
| `ليما_وتيلس_وبجيكت_وبجيكت` | `laima.utils.object.Object` | دالة |
| `ليما_وتيلس_وبجيكت_وبجيكت_أغلق` | `laima.utils.object.Object.close` | دالة |
| `ليما_وتيلس_وبجيكت_وبجيكت_إنشاء` | `laima.utils.object.Object.create` | دالة |
| `ليما_وتيلس_وبجيكت_وبجيكت_اكريت` | `laima.utils.object.Object.acreate` | دالة |
| `ليما_وتيلس_وبجيكت_وبجيكت_اكلوس` | `laima.utils.object.Object.aclose` | دالة |
| `ليما_وتيلس_وبجيكت_وبجيكت_جلب` | `laima.utils.object.Object.get` | دالة |
| `ليما_وتيلس_يمبتي_يمبتي` | `laima.utils.empty.Empty` | دالة |
| `ليما_يكسيبتيونس_ليما_اسينك_خطأ` | `laima.exceptions.LaimaAsyncError` | دالة |
| `ليما_يكسيبتيونس_ليما_خطأ` | `laima.exceptions.LaimaError` | دالة |
| `ليما_يكسيبتيونس_ليما_نوع_خطأ` | `laima.exceptions.LaimaTypeError` | دالة |
