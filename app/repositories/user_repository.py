from flask import g
from werkzeug.security import generate_password_hash, check_password_hash

class UserRepository:
    """Repository per gestione utenti"""
    
    @staticmethod
    def create_user(username, email, password):
        """Crea nuovo utente"""
        db = g.db
        password_hash = generate_password_hash(password)
        cursor = db.execute(
            'INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
            (username, email, password_hash)
        )
        db.commit()
        return cursor.lastrowid
    
    @staticmethod
    def find_by_username(username):
        """Trova utente per username"""
        db = g.db
        user = db.execute(
            'SELECT * FROM users WHERE username = ?',
            (username,)
        ).fetchone()
        return dict(user) if user else None
    
    @staticmethod
    def find_by_email(email):
        """Trova utente per email"""
        db = g.db
        user = db.execute(
            'SELECT * FROM users WHERE email = ?',
            (email,)
        ).fetchone()
        return dict(user) if user else None
    
    @staticmethod
    def verify_password(user, password):
        """Verifica password"""
        if not user:
            return False
        return check_password_hash(user['password_hash'], password)
