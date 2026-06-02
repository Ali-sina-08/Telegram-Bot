import os
from typing import Final
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters, ApplicationBuilder

def load_dotenv(dotenv_path: str = '.env') -> None:
    """
    Minimal dotenv loader to avoid external dependency on python-dotenv.
    Reads KEY=VALUE lines from a .env file and sets them into os.environ
    if not already set.
    """
    try:
        if not os.path.exists(dotenv_path):
            return
        with open(dotenv_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if '=' not in line:
                    continue
                key, val = line.split('=', 1)
                key = key.strip()
                val = val.strip().strip('"').strip("'")
                if key and key not in os.environ:
                    os.environ[key] = val
    except Exception:
        # silently ignore errors reading .env
        pass

# load .env into environment
load_dotenv()

TOKEN: Final = os.getenv('TOKEN')
BOT_USERNAME: Final = os.getenv('BOT_USERNAME')

if not TOKEN:
    raise ValueError('TOKEN is not set. Add TOKEN=... to your .env file.')

if not BOT_USERNAME:
    raise ValueError('BOT_USERNAME is not set. Add BOT_USERNAME=... to your .env file.')


# commands

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE): 
    await update.message.reply_text('Hello! I am a bot who can speak with you.')


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('To find a film or series, just send me its name.')


async def custom_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('this ')


# Response

def handle_response(text: str) -> str:
    processed: str = text.lower()
    
    if 'hello' in processed:
        return 'Hello there! How can I assist you today?'
    
    if 'how are you' in processed:
        return 'I am doing well, thank you! How about you?'
    
    if 'mohammad full name' in processed:
        return 'Mohammad ali bahadori'
    
    if 'was arbeitest du' in processed:
        return 'Metallarbeiter'
    
    if 'wie viele kinder hast du' in processed:
        return '4 Kinder'
    
    if 'wo wohnst du' in processed:
        return 'In münchen'
    
    return 'I am sorry, I do not understand that. Can you please rephrase?'



async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message_type: str = update.message.chat.type
    text: str = update.message.text

    print(f'User ({update.message.chat.id}) in {message_type}:  "{text}"')

    if message_type == 'group':
        if BOT_USERNAME in text:
            new_text: str = text.replace(BOT_USERNAME, '').strip()
            response: str = handle_response(new_text)
        else:
            return
    else:
        response: str = handle_response(text)

    print('Bot:', response)    
    await update.message.reply_text(response)


async def error(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f'Update {update} caused error {context.error}')   


if __name__ == '__main__':
    print('Starting bot...')
    app = Application.builder().token(TOKEN).build()

    #commands
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('help', help_command))
    app.add_handler(CommandHandler('custom', custom_message))

    # messages
    app.add_handler(MessageHandler(filters.TEXT, handle_message))


    # log all errors
    app.add_error_handler(error)

    # polls the bot 
    print('Polling...')
    app.run_polling(poll_interval=3)

