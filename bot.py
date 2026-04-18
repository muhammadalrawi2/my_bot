"""
📢 بوت نسخ رسائل الأسعار من قناة لقناة
يعمل بمكتبة Telethon
"""

import asyncio
import re
from datetime import datetime
from telethon import TelegramClient, events
import config

# ──────────────────────────────────────────────
# إعداد الكلاينت
# ──────────────────────────────────────────────
client = TelegramClient(
    "price_forwarder_session",
    config.API_ID,
    config.API_HASH
)

# ──────────────────────────────────────────────
# استخراج سعر الدولار فقط
# ──────────────────────────────────────────────
def extract_usd_price(text: str) -> str:
    """استخراج سعر البيع والشراء للدولار الأمريكي"""
    try:
        sell_match = re.search(r'البيع\s+([\d,،\.]+)', text)
        buy_match  = re.search(r'الشراء\s+([\d,،\.]+)', text)

        if sell_match and buy_match:
            sell = sell_match.group(1).strip()
            buy  = buy_match.group(1).strip()
            now  = datetime.now().strftime("%H:%M")
            return (
                f"💵 سعر الدولار الأمريكي\n"
                f"🔴 البيع:    {sell}\n"
                f"🟢 الشراء:  {buy}\n"
                f"🕐 {now}"
            )
    except Exception as e:
        print(f"خطأ في الاستخراج: {e}")
    return ""

# ──────────────────────────────────────────────
# فلترة: هل الرسالة تحتوي أسعار دولار؟
# ──────────────────────────────────────────────
def should_forward(text: str) -> bool:
    if not text:
        return False
    return '$$$' in text and 'البيع' in text and 'الشراء' in text

# ──────────────────────────────────────────────
# الحدث الرئيسي
# ──────────────────────────────────────────────
@client.on(events.NewMessage(chats=config.SOURCE_CHANNELS))
async def handler(event):
    try:
        message = event.message
        text = message.text or message.caption or ""

        if not should_forward(text):
            return

        result = extract_usd_price(text)
        if not result:
            return

        for target in config.TARGET_CHANNELS:
            await client.send_message(target, result)

        print(f"✅ تم نشر سعر الدولار - {datetime.now().strftime('%H:%M:%S')}")

    except Exception as e:
        print(f"❌ خطأ: {e}")

# ──────────────────────────────────────────────
# تشغيل البوت
# ──────────────────────────────────────────────
async def main():
    print("🚀 جاري تشغيل البوت...")
    await client.start(phone=config.PHONE_NUMBER)
    print("✅ البوت شغال! يراقب القنوات...")
    print(f"   📥 المصدر: {config.SOURCE_CHANNELS}")
    print(f"   📤 الهدف:  {config.TARGET_CHANNELS}")
    print("   اضغط Ctrl+C للإيقاف\n")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
