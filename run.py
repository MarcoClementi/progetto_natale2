from app import create_app 

app = create_app('development') # Crea l'applicazione Flask utilizzando la factory

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
