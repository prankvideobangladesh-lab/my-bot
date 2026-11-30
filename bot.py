from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8209576208:AAEZv5d8Aq-TdxPfj47q7WX4hw3mbuPvh6c"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("👛 Wallet", callback_data="wallet")],
        [InlineKeyboardButton("📋 Tasks", callback_data="tasks")],
        [InlineKeyboardButton("🏆 Leaderboard", callback_data="leader")],
        [InlineKeyboardButton("🆘 Support", callback_data="support")],
    ]
    text = "👋 স্বাগতম Nexora তে!\n\nনিচ থেকে একটা অপশন বেছে নাও।"
    if update.message:
        await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard))
    else:
        await update.callback_query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    if q.data == "wallet":
        await q.edit_message_text("👛 Wallet\n\nBalance: 0 Coins", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back", callback_data="back")]]))
    elif q.data == "tasks":
        await q.edit_message_text("📋 Tasks\n\nআপাতত কোনো Task নেই।", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back", callback_data="back")]]))
    elif q.data == "leader":
        await q.edit_message_text("🏆 Leaderboard\n\n1. - 0 Coins\n2. - 0 Coins\n3. - 0 Coins", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back", callback_data="back")]]))
    elif q.data == "support":
        await q.edit_message_text("🆘 Support: @prankvideot", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back", callback_data="back")]]))
    elif q.data == "back":
        await start(update, context)

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(buttons))
app.run_polling()
