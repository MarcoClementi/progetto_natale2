from flask import g

class CityRepository:
    """Repository per gestione città"""
    
    @staticmethod
    def create_city(user_id, city_name, notes=None):
        """Crea nuova città"""
        db = g.db
        cursor = db.execute(
            'INSERT INTO cities (user_id, city_name, notes) VALUES (?, ?, ?)',
            (user_id, city_name, notes)
        )
        db.commit()
        return cursor.lastrowid
    
    @staticmethod
    def find_by_id(city_id):
        """Trova città per ID"""
        db = g.db
        city = db.execute(
            'SELECT * FROM cities WHERE id = ?',
            (city_id,)
        ).fetchone()
        return dict(city) if city else None
    
    @staticmethod
    def find_user_cities(user_id):
        """Trova tutte le città di un utente"""
        db = g.db
        cities = db.execute(
            'SELECT * FROM cities WHERE user_id = ? ORDER BY created_at DESC',
            (user_id,)
        ).fetchall()
        return [dict(city) for city in cities]
    
    @staticmethod
    def update_city(city_id, city_name=None, notes=None):
        """Aggiorna città"""
        db = g.db
        if city_name:
            db.execute('UPDATE cities SET city_name = ? WHERE id = ?', (city_name, city_id))
        if notes is not None:
            db.execute('UPDATE cities SET notes = ? WHERE id = ?', (notes, city_id))
        db.commit()
        return True
    
    @staticmethod
    def delete_city(city_id):
        """Elimina città"""
        db = g.db
        db.execute('DELETE FROM cities WHERE id = ?', (city_id,))
        db.commit()
        return True
    
    @staticmethod
    def city_exists(user_id, city_name):
        """Verifica se città esiste"""
        db = g.db
        city = db.execute(
            'SELECT id FROM cities WHERE user_id = ? AND city_name = ?',
            (user_id, city_name)
        ).fetchone()
        return city is not None
