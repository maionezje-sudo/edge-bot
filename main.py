"""Edge of the World - Western MMO Bot"""

import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from handlers import register_handlers
from players import players_db

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

async def main():
    """Starting bot"""
    await players_db.init()
    logger.info("Database initialized")

    register_handlers(dp)
    logger.info("Handlers registered")

    logger.info("Edge of the World Bot started!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
