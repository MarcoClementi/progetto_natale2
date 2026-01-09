#  MeteoSimple - App Meteo Flask by Marco Clementi

**Progetto Flask per il corso di Sviluppo Web**  
Versione ottimizzata del mio vecchio progetto MeteoApp, con miglioramenti nell'architettura e funzionalità aggiuntive.

---

##  Descrizione

MeteoSimple è un'applicazione web per cercare e salvare informazioni meteorologiche delle tue città preferite, integrando l'API OpenWeatherMap.Prendendo spunto da 
un mio vecchio progetto.

###  Funzionalità dell'App

-  **Autenticazione**: Login, registrazione e logout
-  **Ricerca Meteo**: Dati in tempo reale da OpenWeatherMap
-  **CRUD Città**: Crea, visualizza, modifica ed elimina città
-  **Storico**: Vedi le tue ultime 20 ricerche meteo

---


---

##  Architettura

```
meteosimple/
├── app/
│   ├── __init__.py              # Application Factory
│   ├── blueprints/              # Moduli separati
│   │   ├── auth.py             # Autenticazione
│   │   └── main.py             # Funzionalità principali
│   ├── repositories/            # Repository Pattern
│   │   ├── user_repository.py
│   │   ├── city_repository.py
│   │   └── weather_history_repository.py
│   ├── services/
│   │   └── weather_service.py  # Integrazione API
│   └── templates/               # Template Jinja2
│       ├── base/base.html      # Template base
│       ├── auth/               # Login/Register
│       └── main/               # Dashboard, città, meteo
├── instance/                    # Database (creato automaticamente)
├── config.py                    # Configurazione
├── schema.sql                   # Schema database
├── run.py                       # Avvia l'app
├── requirements.txt             # Dipendenze
└── .gitignore                  # File da ignorare
```

###  Database

**users**: id, username, email, password_hash  
**cities**: id, user_id, city_name, notes  
**weather_history**: id, user_id, city_name, temperature, description

---

## Passaggi per l'installazione

### 1. Clona/Scarica
```bash
cd meteosimple
```

### 2. Crea Virtual Environment
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

### 3. Installa Dipendenze
```bash
pip install -r requirements.txt
```

### 4. Configura API Key
1. Registrati su [OpenWeatherMap](https://openweathermap.org/api)
2. Copia la tua API key
3. Apri `config.py`
4. Sostituisci `'YOUR_API_KEY_HERE'` con la tua chiave

### 5. Per avviare ti basta:
```bash
python run.py
```

Vai su: **http://localhost:5000**

---

##  Come Usare

1. **Registrati** con username, email e password
2. **Login** con le tue credenziali
3. **Cerca meteo** inserendo una città nella dashboard
4. **Salva città** nella tua lista personale
5. **Consulta storico** delle tue ricerche

---



---

##  Schemino ER

```
users (1) ─── (N) cities
  │
  └─── (N) weather_history
```

**Relazioni dell'app**:
- Un utente può avere molte città
- Un utente può avere molte ricerche nello storico

---



---

## Problemi Comuni

**"API key not found"**  
→ Configura la chiave in `config.py`

**"Import Error"**  
→ Attiva il virtual environment

**Database non si crea**  
→ Verifica permessi cartella `instance/`

---

##  Autore

**[Marco Clementi]**  
Corso: Info25/26  
Anno: 2026

---

---

##  Credits(un grazie ai miei amici)

- OpenWeatherMap per l'API
- Bootstrap per il CSS
- Flask framework

---

**Buon utilizzo!**
