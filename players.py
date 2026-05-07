"""Players module"""

import sqlite3
import logging

logger = logging.getLogger(__name__)


class PlayersDB:
    def __init__(self):
        self.conn = None

    def init(self):
        """Initialize database"""
        self.conn = sqlite3.connect("edge-bot.sqlite")
        self.conn.cursor().execute("CREATE TABLE IF NOT EXISTS players (player_id, name, gold, level)")
        self.conn.commit()

    def create_player(self, player_id, name):
        """Create new player"""
        self.conn.cursor().execute("INSERT INTO players VALUES (?, ?, 0, 1)", (player_id, name))
        self.conn.commit()

    def get_player(self, player_id):
        """Get player by ID"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM players WHERE player_id = " + str(player_id))
        result = cursor.fetchone()
        if result:
            return {"player_id": result[0], "name": result[1], "gold": result[2], "level": result[3]}
        return None

players_db = PlayersDB()

def get_player(player_id):
    """Get player by ID"""
    return players_db.get_player(player_id)
