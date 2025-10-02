import logging
import asyncio
import math
import os
import time
from PIL import Image

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

try:
    from hachoir.metadata import extractMetadata
    from hachoir.parser import createParser
    HACHOIR_AVAILABLE = True
except ImportError:
    HACHOIR_AVAILABLE = False
    logger.warning("hachoir not available, some features may not work")

from config import Config
from translation import Translation


async def send_splitted_file(bot, update, tg_send_type, thumb_image_path, splited_file, tmp_directory_for_each_user, description, usermsg):
    """Send splitted file to Telegram"""
    try:
        width = 0
        height = 0
        duration = 0
        
        # Extract metadata for videos
        if tg_send_type != "doc" and HACHOIR_AVAILABLE:
            try:
                metadata = extractMetadata(createParser(splited_file))
                if metadata is not None and metadata.has("duration"):
                    duration = metadata.get('duration').seconds
            except Exception as e:
                logger.error(f"Metadata extraction error: {e}")

        # Handle thumbnail
        thumb = await get_thumbnail(thumb_image_path, splited_file, tmp_directory_for_each_user, duration, tg_send_type)
        
        start_time = time.time()
        
        if tg_send_type == "vid":
            await update.reply_chat_action("upload_video")
            await bot.send_video(
                chat_id=update.chat.id,
                video=splited_file,
                caption=description,
                parse_mode="HTML",
                duration=duration,
                width=width or 320,
                height=height or 240,
                supports_streaming=True,
                thumb=thumb,
                reply_to_message_id=update.message_id,
                progress=progress_for_pyrogram,
                progress_args=(
                    Translation.UPLOAD_START,
                    usermsg,
                    start_time
                )
            )
        elif tg_send_type == "doc":
            await update.reply_chat_action("upload_document")
            await bot.send_document(
                chat_id=update.chat.id,
                document=splited_file,
                thumb=thumb,
                caption=description,
                parse_mode="HTML",
                reply_to_message_id=update.message_id,
                progress=progress_for_pyrogram,
                progress_args=(
                    Translation.UPLOAD_START,
                    usermsg,
                    start_time
                )
            )
            
    except Exception as e:
        logger.error(f"Error sending splitted file: {e}")
        await update.reply_text(f"❌ Upload failed: {str(e)}")


async def send_file(bot, update, tg_send_type, thumb_image_path, download_directory, tmp_directory_for_each_user, description, usermsg):
    """Send complete file to Telegram"""
    try:
        width = 0
        height = 0
        duration = 0
        
        # Extract metadata for videos
        if tg_send_type != "doc" and HACHOIR_AVAILABLE:
            try:
                metadata = extractMetadata(createParser(download_directory))
                if metadata is not None and metadata.has("duration"):
                    duration = metadata.get('duration').seconds
            except Exception as e:
                logger.error(f"Metadata extraction error: {e}")

        # Handle thumbnail
        thumb = await get_thumbnail(thumb_image_path, download_directory, tmp_directory_for_each_user, duration, tg_send_type)
        
        start_time = time.time()
        
        if tg_send_type == "vid":
            await update.reply_chat_action("upload_video")
            await bot.send_video(
                chat_id=update.chat.id,
                video=download_directory,
                caption=description,
                parse_mode="HTML",
                duration=duration,
                width=width or 320,
                height=height or 240,
                supports_streaming=True,
                thumb=thumb,
                reply_to_message_id=update.message_id,
                progress=progress_for_pyrogram,
                progress_args=(
                    Translation.UPLOAD_START,
                    usermsg,
                    start_time
                )
            )
        elif tg_send_type == "doc":
            await update.reply_chat_action("upload_document")
            await bot.send_document(
                chat_id=update.chat.id,
                document=download_directory,
                thumb=thumb,
                caption=description,
                parse_mode="HTML",
                reply_to_message_id=update.message_id,
                progress=progress_for_pyrogram,
                progress_args=(
                    Translation.UPLOAD_START,
                    usermsg,
                    start_time
                )
            )
            
    except Exception as e:
        logger.error(f"Error sending file: {e}")
        await update.reply_text(f"❌ Upload failed: {str(e)}")


async def get_thumbnail(thumb_image_path, file_path, tmp_directory, duration, tg_send_type):
    """Get or generate thumbnail for file"""
    try:
        if os.path.exists(thumb_image_path):
            # Process existing thumbnail
            try:
                if HACHOIR_AVAILABLE:
                    metadata = extractMetadata(createParser(thumb_image_path))
                    width = metadata.get("width") if metadata and metadata.has("width") else 0
                    height = metadata.get("height") if metadata and metadata.has("height") else 0
                
                # Convert and resize thumbnail
                with Image.open(thumb_image_path) as img:
                    img = img.convert("RGB")
                    if tg_send_type == "doc":
                        img = img.resize((320, height)) if height > 0 else img.resize((320, 320))
                    else:
                        img = img.resize((90, height)) if height > 0 else img.resize((90, 160))
                    img.save(thumb_image_path)
                return thumb_image_path
            except Exception as e:
                logger.error(f"Thumbnail processing error: {e}")
                return None
        else:
            # Generate screenshot for video
            if tg_send_type == "vid":
                return await take_screen_shot(file_path, tmp_directory, duration / 2 if duration > 0 else 10)
    except Exception as e:
        logger.error(f"Thumbnail generation error: {e}")
    
    return None


async def progress_for_pyrogram(current, total, ud_type, message, start):
    """Progress callback for uploads"""
    try:
        now = time.time()
        diff = now - start
        
        if round(diff % 5.00) == 0 or current == total:
            percentage = current * 100 / total
            speed = current / diff if diff > 0 else 0
            elapsed_time = round(diff) * 1000
            time_to_completion = round((total - current) / speed) * 1000 if speed > 0 else 0
            estimated_total_time = elapsed_time + time_to_completion
            
            elapsed_time = TimeFormatter(milliseconds=elapsed_time)
            estimated_total_time = TimeFormatter(milliseconds=estimated_total_time)

            progress = "[{0}{1}] \n<b>Progress:</b> {2}%\n".format(
                ''.join(["█" for _ in range(math.floor(percentage / 5))]),
                ''.join(["░" for _ in range(20 - math.floor(percentage / 5))]),
                round(percentage, 2))

            tmp = progress + "<b>Downloaded:</b> {0} of {1}\n<b>Speed:</b> {2}/s\n<b>ETA:</b> {3}\n".format(
                humanbytes(current),
                humanbytes(total),
                humanbytes(speed),
                estimated_total_time if estimated_total_time != '' else "0s"
            )
            
            try:
                await message.edit(text=f"{ud_type}\n{tmp}")
            except Exception as e:
                logger.debug(f"Progress update failed: {e}")
    except Exception as e:
        logger.error(f"Progress error: {e}")


def humanbytes(size):
    """Convert bytes to human readable format"""
    if not size:
        return "0 B"
        
    power = 2**10
    n = 0
    power_labels = {0: 'B', 1: 'KB', 2: 'MB', 3: 'GB', 4: 'TB'}
    
    while size > power and n < len(power_labels) - 1:
        size /= power
        n += 1
        
    return f"{size:.2f} {power_labels[n]}"


def TimeFormatter(milliseconds: int) -> str:
    """Convert milliseconds to readable time"""
    seconds, milliseconds = divmod(int(milliseconds), 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    days, hours = divmod(hours, 24)
    
    time_parts = []
    if days > 0:
        time_parts.append(f"{days}d")
    if hours > 0:
        time_parts.append(f"{hours}h")
    if minutes > 0:
        time_parts.append(f"{minutes}m")
    if seconds > 0:
        time_parts.append(f"{seconds}s")
        
    return " ".join(time_parts) if time_parts else "0s"


async def take_screen_shot(video_file, output_directory, ttl):
    """Take screenshot from video"""
    try:
        out_put_file_name = os.path.join(output_directory, f"{int(time.time())}.jpg")
        
        # Use ffmpeg to capture screenshot
        command = [
            "ffmpeg",
            "-ss", str(ttl),
            "-i", video_file,
            "-vframes", "1",
            "-q:v", "2",
            out_put_file_name
        ]
        
        process = await asyncio.create_subprocess_exec(
            *command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        
        await process.communicate()
        
        if os.path.exists(out_put_file_name):
            return out_put_file_name
        else:
            logger.error("Screenshot generation failed")
            return None
            
    except Exception as e:
        logger.error(f"Screenshot error: {e}")
        return None
