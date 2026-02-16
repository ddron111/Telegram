from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import os

TOKEN = os.environ[8049438960:AAG6Est_6lu_ciwa8wfq3MIymP4jWGeHwpM]
ADMIN_ID = int(os.environ[5663694168])

# Словарь для связи: user_id → username
users = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Бот работает! Отправь сообщение администратору.")

# Когда пользователь пишет
async def handle_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.chat.id
    username = update.message.from_user.username
    text = update.message.text

    users[user_id] = username

    # Пересылаем сообщение тебе
    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"{username}: {text}"  # только username, ID скрыт
    )

    # Сообщаем пользователю, что сообщение доставлено
    await context.bot.send_message(chat_id=user_id, text="Сообщение отправлено администратору!")

# Ты отвечаешь через команду /reply username текст
async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat.id != ADMIN_ID:
        return  # Только администратор может использовать

    try:
        username = context.args[0]
        reply_text = " ".join(context.args[1:])
    except:
        await update.message.reply_text("Используй: /reply username сообщение")
        return

    # Ищем chat_id пользователя по username
    target_id = None
    for uid, uname in users.items():
        if uname == username:
            target_id = uid
            break

    if target_id:
        await context.bot.send_message(chat_id=target_id, text=reply_text)
        await update.message.reply_text(f"Ответ отправлен {username}")
    else:
        await update.message.reply_text(f"Пользователь {username} не найден")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_user))
app.add_handler(CommandHandler("reply", reply))

print("Бот запущен...")
app.run_polling()
