from config import Config

class Translation(object):
    START_TEXT = f"""<b>🤖 Hello {Config.BOT_USERNAME} User!</b>
    
I am a <b>Mega.nz Downloader Bot</b> created by <a href="https://t.me/GhostKiller777">GhostKiller777</a>!

🚀 <b>Features:</b>
• Download Mega.nz files & videos
• Custom captions & thumbnails  
• Files larger than 2GB support
• Fast download & upload

📥 <b>Just send me a Mega.nz link!</b>

Press /help for more details!

<b>🌟 Developer:</b> @GhostKiller777
<b>📱 GitHub:</b> kalix4"""
    
    DOWNLOAD_START = "⬇️ <b>Downloading to server...</b>\n<code>Please wait, upload will start soon...</code>"
    UPLOAD_START = "⬆️ <b>Uploading to Telegram...</b>"
    AFTER_SUCCESSFUL_UPLOAD_MSG_WITH_TS = "✅ <b>Downloaded in {} seconds</b>\n<b>Uploaded in {} seconds</b>\n\n<b>Thanks for using me! ❤️</b>"
    SAVED_CUSTOM_THUMB_NAIL = "✅ <b>Custom thumbnail saved!</b>\nThis image will be used in your next uploads.\n\nUse /deletethumbnail to remove it."
    DEL_ETED_CUSTOM_THUMB_NAIL = "✅ <b>Custom thumbnail cleared!</b>\nYou'll now get auto-generated thumbnails."

    HELP_USER = f"""<b>🔧 How to use {Config.BOT_USERNAME}:</b>

<u>Basic Usage:</u>
• Send any Mega.nz file/video link
• I'll download and upload it to Telegram

<u>Advanced Features:</u>
• <b>Custom Thumbnail:</b> Send image before link
• <b>Custom Caption:</b> Reply to file with text
• <b>Large Files:</b> Files >2GB automatically split

<u>Commands:</u>
/start - Start the bot
/help - This message  
/deletethumbnail - Remove custom thumbnail

<u>Important Notes:</u>
• Folder links not supported
• Links must be public & valid
• No password protected files

<b>👨‍💻 Developer:</b> @GhostKiller777
<b>💻 Source Code:</b> GitHub/kalix4"""

# Create translation instance
Translation = Translation()