import os # Per la gestione dei percorsi e delle variabili d'ambiente

class Config:
    """Configurazione dell'applicazione"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-2024'
    DATABASE = os.path.join('instance', 'meteosimple.db')
    
    # API OpenWeatherMap - INSERISCI LA TUA CHIAVE
    OPENWEATHER_API_KEY = os.environ.get('OPENWEATHER_API_KEY') or 'your_api_key_here'
    
    # Sessioni utente
    PERMANENT_SESSION_LIFETIME = 3600  # 1 ora

# Configurazione per lo sviluppo
class DevelopmentConfig(Config):
    DEBUG = True

# Dizionario delle configurazioni
config = {
    'development': DevelopmentConfig,
    'default': DevelopmentConfig
}
