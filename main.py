import asyncio
import os
from pyrogram import Client, filters

API_ID = int(os.environ.get("API_ID", "38420589")) 
API_HASH = os.environ.get("API_HASH", "096b7d947fcf098e4ddd75fe37c73f4e")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8685489421:AAG7iBow46xAXRy93CpSRql6XbY-9sSzoP8")
CHANNEL_ID = int(os.environ.get("CHANNEL_ID", "-1003763673479"))

app = Client("FileStoreBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.command("start") & filters.private)
async def start_command(client, message):
    text = message.text.split()
    if len(text) > 1:
        try:
            msg_id = int(text[1])
            sent_msg = await client.copy_message(
                chat_id=message.chat.id,
                from_chat_id=CHANNEL_ID,
                message_id=msg_id
            )
            warning_msg = await message.reply_text(
                "⚠️ ဒီဖိုင်ကို 24 hours အတွင်း အလိုအလျောက်ဖျက်ပါမည်။\n\n"
                "⚠️ This file will be automatically deleted after 24 hours."
            )
            await asyncio.sleep(86400)
            await sent_msg.delete()
            await warning_msg.delete()
        except Exception as e:
            await message.reply_text("ဖိုင်ရှာမတွေ့ပါ သို့မဟုတ် ဖျက်ပြီးသားဖြစ်နေပါသည်။")
    else:
        await message.reply_text("မင်္ဂလာပါ။ ဖိုင်ရယူရန် သက်ဆိုင်ရာ Link ကို နှိပ်ပါ။")

app.run()
