# 📢 بوت نسخ رسائل الأسعار - تيليكرام

## كيف يشتغل؟
البوت يراقب قناة (أو أكثر) ويرسل الرسائل اللي تحتوي أسعار لقناتك تلقائياً.

---

## 🛠️ خطوات التثبيت

### الخطوة 1 — تثبيت بايثون
تأكد عندك Python 3.8+ مثبت:
```
python --version
```

### الخطوة 2 — تثبيت المكتبات
```bash
pip install -r requirements.txt
```

### الخطوة 3 — الحصول على API ID و API Hash
1. افتح: https://my.telegram.org
2. سجل دخول برقمك
3. اذهب لـ "API Development Tools"
4. أنشئ تطبيق جديد
5. انسخ **App api_id** و **App api_hash**

### الخطوة 4 — إعداد config.py
افتح ملف `config.py` وغيّر:

```python
API_ID   = 12345678          # رقمك من my.telegram.org
API_HASH = "abc123..."       # الهاش من my.telegram.org
PHONE_NUMBER = "+9647501234567"

SOURCE_CHANNELS = ["اسم_القناة_المصدر"]
TARGET_CHANNELS = ["اسم_قناتك"]
```

### الخطوة 5 — تشغيل البوت
```bash
python bot.py
```
أول مرة سيطلب منك رمز التحقق على تيليكرام، ادخله وبعدها يشتغل تلقائياً.

---

## ⚙️ خيارات الإعداد

| الخيار | الوصف |
|--------|-------|
| `FORWARD_ALL` | `True` = ينسخ كل الرسائل |
| `FILTER_BY_SYMBOLS` | يفلتر بناءً على $، أرقام، عملات |
| `KEYWORDS` | قائمة كلمات للبحث عنها |
| `HEADER` | نص يُضاف في أول الرسالة |
| `FOOTER` | نص يُضاف في آخر الرسالة |
| `ADD_TIMESTAMP` | إضافة الوقت |
| `REMOVE_LINKS` | حذف الروابط |
| `FORWARD_MEDIA` | نسخ الصور مع الرسالة |

---

## 🚀 تشغيل مستمر على سيرفر (اختياري)

### على Linux/VPS:
```bash
nohup python bot.py > log.txt 2>&1 &
```

### أو باستخدام screen:
```bash
screen -S pricebot
python bot.py
# اضغط Ctrl+A ثم D للخروج بدون إيقاف
```

---

## ❓ مشاكل شائعة

**"FloodWaitError"** → البوت راح يستنى تلقائياً، لا تتدخل

**"ChannelPrivateError"** → تأكد حسابك مشترك في القناة المصدر

**"ChatAdminRequiredError"** → تأكد حسابك أدمن في قناتك الهدف

---

## 📁 الملفات
```
telegram_price_bot/
├── bot.py           # الكود الرئيسي
├── config.py        # الإعدادات (عدّل هذا الملف)
├── requirements.txt # المكتبات المطلوبة
└── README.md        # هذا الملف
```
