"""Handlers for the bot"""

from aiogram import types
from aiogram.filters import Command
from players import get_player, players_db

async def start(message: types.Message):
    """Handle /start command"""
    user = message.from_user
    player = get_player(user.id)
    
    if player:
        await message.answer(f"Welcome back, {player['name']}!")
    else:
        name = user.first_name
        players_db.create_player(user.id, name)
        await message.answer(f"Hello, {name}! You are registered!")

async def profile(message: types.Message):
    """Handle /profile command"""
    user = message.from_user
    player = get_player(user.id)
    
    if not player:
        await message.answer("You are not registered. Use /start")
        return
    
    await message.answer(f"Player: {player['name']}\nGold: {player['gold']}\nLevel: {player['level']}")

def register_handlers(dp):
    """Register all command handlers"""
    dp.message.register(start, Command("start"))
    dp.message.register(profile, Command("profile"))
