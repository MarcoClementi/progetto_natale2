from flask import g

class WeatherHistoryRepository:
    """Repository per storico ricerche meteo"""
    
    @staticmethod
    def save_search(user_id, city_name, temperature, description):
        """Salva ricerca meteo"""
        db = g.db
        cursor = db.execute(
            '''INSERT INTO weather_history (user_id, city_name, temperature, description) 
               VALUES (?, ?, ?, ?)''',
            (user_id, city_name, temperature, description)
        )
        db.commit()
        return cursor.lastrowid
    
    @staticmethod
    def get_recent_searches(user_id, limit=10):
        """Ottiene le ultime ricerche"""
        db = g.db
        searches = db.execute(
            '''SELECT * FROM weather_history 
               WHERE user_id = ? 
               ORDER BY searched_at DESC 
               LIMIT ?''',
            (user_id, limit)
        ).fetchall()
        return [dict(search) for search in searches]
    
    @staticmethod
    def count_searches(user_id):
        """Conta totale ricerche utente"""
        db = g.db
        result = db.execute(
            'SELECT COUNT(*) as count FROM weather_history WHERE user_id = ?',
            (user_id,)
        ).fetchone()
        return result['count']
