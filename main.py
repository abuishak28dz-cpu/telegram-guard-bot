import os
import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# === الإعدادات ===
BOT_TOKEN = os.getenv("BOT_TOKEN")
ALLOWED_LINKS = ["protomax.cloud"]
SENSITIVE_WORDS = ["سكس", "xxx", "عار", "مخدرات", "hack", "porn", "إساءة", "fichier", "stream"]
ADMIN_IDS = {8094975252}  # ← غيّر هذا إلى معرفك الحقيقي!

logging.basicConfig(level=logging.INFO)

async def check_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id
    msg = update.message

    if user_id in ADMIN_IDS:
        return

    # --- منع الصور ---
    if msg.photo:
        await msg.delete()
        await context.bot.send_message(
            chat_id=chat_id,
            text="⚠️ عذرًا، إرسال الصور غير مسموح في هذه المجموعة.\n"
                 "نقدّر تعاونك للحفاظ على بيئة نقية ومُنظمة."
        )
        return

    # --- فحص النص ---
    text = (msg.text or "").lower()

    for word in SENSITIVE_WORDS:
        if word in text:
            await msg.delete()
            await context.bot.send_message(
                chat_id=chat_id,
                text="🚫 تم حذف رسالتك لاحتوائها على محتوى لا يتوافق مع قيم مجتمعنا.\n"
                     "نرجو الالتزام باللغة المهذبة والمحترمة."
            )
            return

    # --- روابط غير موثوقة ---
    if "http://" in text or "https://" in text:
        if not any(domain in text for domain in ALLOWED_LINKS):
            await msg.delete()
            await context.bot.send_message(
                chat_id=chat_id,
                text="🔗 الروابط الخارجية مسموح بها فقط من مصادر موثوقة.\n"
                     "يُرجى تجنب مشاركة روابط مشبوهة لحماية الجميع."
            )
            return

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, check_message))
    app.run_polling()

if __name__ == "__main__":
    main()
