import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("TELEGRAM_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Olá! 👋 Sou o Crypto Adviser AI 🇵🇹\n\n"
        "Vou ajudar-te a analisar criptomoedas, acompanhar a tua carteira "
        "e avaliar oportunidades.\n\n"
        "Comandos disponíveis:\n"
        "/analise\n"
        "/carteira\n"
        "/oportunidades\n"
        "/relatorio"
    )

async def analise(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 Análise inicial:\n\n"
        "Ainda estou a ser configurado.\n"
        "Vou analisar mercado, risco e oportunidades quando estiver ligado."
    )

async def carteira(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💰 Carteira:\n\n"
        "Ainda não existem compras registadas."
    )

async def oportunidades(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 A procurar oportunidades...\n\n"
        "O sistema de análise ainda está a ser configurado."
    )

async def relatorio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📅 Relatório diário:\n\n"
        "Configuração em progresso."
    )

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("analise", analise))
    app.add_handler(CommandHandler("carteira", carteira))
    app.add_handler(CommandHandler("oportunidades", oportunidades))
    app.add_handler(CommandHandler("relatorio", relatorio))

    app.run_polling()

if __name__ == "__main__":
    main()