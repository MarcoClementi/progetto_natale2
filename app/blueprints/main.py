from flask import Blueprint, render_template, request, redirect, url_for, flash, session # Blueprint per le funzionalità principali
from app.blueprints.auth import login_required                                           # Decoratore per proteggere le rotte
from app.repositories.city_repository import CityRepository                              # Repository per la gestione delle città
from app.repositories.weather_history_repository import WeatherHistoryRepository         # Repository per la gestione dello storico meteo
from app.services.weather_service import WeatherService                                  # Servizio per interagire con l'API meteo

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Homepage principale (READ)"""
    if 'user_id' in session:
        return redirect(url_for('main.dashboard'))
    return render_template('main/index.html') # Homepage per utenti non loggati

@main_bp.route('/dashboard')
@login_required
def dashboard():
    """Dashboard principale dell'utente"""
    user_id = session.get('user_id')
    cities = CityRepository.find_user_cities(user_id)
    recent = WeatherHistoryRepository.get_recent_searches(user_id, 5)
    total = WeatherHistoryRepository.count_searches(user_id)
    
    return render_template('main/dashboard.html',
                          cities=cities,
                          recent_searches=recent,
                          total_searches=total)

@main_bp.route('/search', methods=['POST'])
@login_required
def search_weather():
    """Cerca meteo"""
    city = request.form.get('city', '').strip()
    
    if not city:
        flash('Inserisci il nome di una città.', 'warning')
        return redirect(url_for('main.dashboard'))
    
    weather_service = WeatherService()
    weather = weather_service.fetch_weather(city)
    
    if not weather.get('success'):
        flash(weather.get('error', 'Errore nella ricerca'), 'danger')
        return redirect(url_for('main.dashboard'))
    
    # Salva nello storico
    user_id = session.get('user_id')
    try:
        WeatherHistoryRepository.save_search(
            user_id, 
            weather['city_name'],
            weather['temperature'],
            weather['description']
        )
    except:
        pass  # Non bloccare se il salvataggio fallisce
    
    return render_template('main/weather.html', weather=weather)

@main_bp.route('/cities')
@login_required
def cities():
    """Lista città (READ)"""
    user_id = session.get('user_id')
    all_cities = CityRepository.find_user_cities(user_id)
    return render_template('main/cities.html', cities=all_cities)

@main_bp.route('/cities/add', methods=['GET', 'POST'])
@login_required
def add_city():
    """Aggiungi città (CREATE)"""
    if request.method == 'POST':
        user_id = session.get('user_id')
        city_name = request.form.get('city_name', '').strip()
        notes = request.form.get('notes', '').strip()
        
        if not city_name:
            flash('Nome città obbligatorio.', 'danger')
            return render_template('main/city_form.html')
        
        if CityRepository.city_exists(user_id, city_name):
            flash('Città già salvata.', 'warning')
            return redirect(url_for('main.cities'))
        
        try:
            CityRepository.create_city(user_id, city_name, notes)
            flash(f'{city_name} aggiunta!', 'success')
            return redirect(url_for('main.cities'))
        except Exception as e:
            flash(f'Errore: {str(e)}', 'danger')
    
    return render_template('main/city_form.html', city=None)

@main_bp.route('/cities/edit/<int:city_id>', methods=['GET', 'POST'])
@login_required
def edit_city(city_id):
    """Modifica città (UPDATE)"""
    city = CityRepository.find_by_id(city_id)
    
    if not city or city['user_id'] != session.get('user_id'):
        flash('Città non trovata.', 'danger')
        return redirect(url_for('main.cities'))
    
    if request.method == 'POST':
        city_name = request.form.get('city_name', '').strip()
        notes = request.form.get('notes', '').strip()
        
        if not city_name:
            flash('Nome città obbligatorio.', 'danger')
            return render_template('main/city_form.html', city=city)
        
        try:
            CityRepository.update_city(city_id, city_name, notes)
            flash('Città aggiornata!', 'success')
            return redirect(url_for('main.cities'))
        except Exception as e:
            flash(f'Errore: {str(e)}', 'danger')
    
    return render_template('main/city_form.html', city=city)

@main_bp.route('/cities/delete/<int:city_id>', methods=['POST'])
@login_required
def delete_city(city_id):
    """Elimina città (DELETE)"""
    city = CityRepository.find_by_id(city_id)
    
    if not city or city['user_id'] != session.get('user_id'):
        flash('Città non trovata.', 'danger')
        return redirect(url_for('main.cities'))
    
    try:
        CityRepository.delete_city(city_id)
        flash('Città eliminata!', 'success')
    except Exception as e:
        flash(f'Errore: {str(e)}', 'danger')
    
    return redirect(url_for('main.cities'))

@main_bp.route('/history')
@login_required
def history():
    """Storico ricerche"""
    user_id = session.get('user_id')
    searches = WeatherHistoryRepository.get_recent_searches(user_id, 20)
    return render_template('main/history.html', searches=searches)
