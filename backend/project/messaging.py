# import pywhatkit
import telegram
from telegram.constants import ParseMode

import asyncio



# def whatsapp_messaging(groupID=None, message=None):
#     try:
#         pywhatkit.sendwhatmsg_to_group_instantly(groupID, message)
#         print("Success in sending whatsapp message")

#     except Exception as e:
#         print("Error in sending whatsapp message: ", e)


async def telegram_messaging(api_key=None, chat_id=None, message=None, parse_mode=ParseMode.MARKDOWN):
    bot = telegram.Bot(token=api_key)
    async with bot:
        await bot.send_message(chat_id=chat_id, text=message, parse_mode=parse_mode)


