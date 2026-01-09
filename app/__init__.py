import os
import sqlite3
from flask import Flask, g

def create_app(config_name='default'):
    """Application Factory - crea l'applicazione Flask"""
    app = Flask(__name__)
    
    # Carica configurazione
    from config import config
    app.config.from_object(config[config_name])
    
    # Crea cartella instance
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass
    
    # Inizializza database
    init_db(app)
    
    # Registra blueprints 
    from app.blueprints.auth import auth_bp
    from app.blueprints.main import main_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    
    # Gestione database per request 
    @app.before_request
    def before_request():
        g.db = get_db(app)
    
    @app.teardown_appcontext 
    def close_db(error):
        db = g.pop('db', None)
        if db is not None:
            db.close()
    
    # Rendi disponibile user nei template
    @app.context_processor
    def inject_user():
        from flask import session
        return dict(current_user=session.get('user'))
    
    return app

def get_db(app):
    """Ottiene connessione database dalla app context g o crea una nuova se non esiste"""
    if 'db' not in g:
        g.db = sqlite3.connect(
            app.config['DATABASE'],
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row
    return g.db

def init_db(app):
    """Inizializza il database se non esiste gia'"""
    db_path = app.config['DATABASE']
    if not os.path.exists(db_path):
        with app.app_context():
            db = get_db(app)
            with app.open_resource('../schema.sql', mode='r') as f:
                db.cursor().executescript(f.read())
            db.commit()
