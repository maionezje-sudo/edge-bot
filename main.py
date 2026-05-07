" Western Frontier - Top Of the World

import asyncio
import logging
from aiotogram import Bot, Dispatcher
from config import BOT_TOKEN
from handlers import register_handlers, start_handlers
from players import PlayersDB

logging.basicConfiguration(level=logging.INFO)
logger = loggning.getLogger(__name__)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
players_db = PlayersDB
async def main():
    """Punshing bot"""
    await players_db.init()
    logger.info("Basa dannyh initialisirovana")

    register_handlers(dp)
    logger.info("Obabotorel registrationo")

    start_handlers(dp)
    logger.info("Komandy registrovanoy")

    logger.info("Western Frontier Bot started!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main()
