from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.repositories.user_repository import UserRepository
from functools import wraps    

auth_bp = Blueprint('auth', __name__) # Blueprint per l'autenticazione e registrazione 

def login_required(f):
    """Decorator per proteggere le rotte che richiedono il login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Devi effettuare il login.', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Registrazione"""
    if 'user_id' in session:
        return redirect(url_for('main.dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm = request.form.get('confirm_password', '')
        
        # Validazione input 
        if not username or len(username) < 3:
            flash('Username deve essere almeno 3 caratteri.', 'danger')
            return render_template('auth/register.html')
        
        if not email or '@' not in email:
            flash('Email non valida.', 'danger')
            return render_template('auth/register.html')
        
        if not password or len(password) < 6:
            flash('Password deve essere almeno 6 caratteri.', 'danger')
            return render_template('auth/register.html')
        
        if password != confirm:
            flash('Le password non coincidono.', 'danger')
            return render_template('auth/register.html')
        
        # Verifica se esiste già
        if UserRepository.find_by_username(username):
            flash('Username già in uso.', 'danger')
            return render_template('auth/register.html')
        
        if UserRepository.find_by_email(email):
            flash('Email già registrata.', 'danger')
            return render_template('auth/register.html')
        
        # Crea utente nuovo
        try:
            UserRepository.create_user(username, email, password)
            flash('Registrazione completata! Effettua il login.', 'success')
            return redirect(url_for('auth.login'))
        except Exception as e:
            flash(f'Errore: {str(e)}', 'danger')
    
    return render_template('auth/register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Login utente"""
    if 'user_id' in session:
        return redirect(url_for('main.dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        if not username or not password:
            flash('Username e password obbligatori.', 'danger')
            return render_template('auth/login.html')
        
        user = UserRepository.find_by_username(username)
        
        if user and UserRepository.verify_password(user, password):
            session.clear()
            session['user_id'] = user['id']
            session['username'] = user['username']
            session.permanent = True
            flash(f'Benvenuto, {user["username"]}!', 'success')
            return redirect(url_for('main.dashboard'))
        else:
            flash('Credenziali non valide.', 'danger')
    
    return render_template('auth/login.html')

@auth_bp.route('/logout')
def logout():
    """Logout"""
    username = session.get('username', 'Utente')
    session.clear()
    flash(f'Arrivederci, {username}!', 'info')
    return redirect(url_for('auth.login'))
