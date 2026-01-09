import datetime as dt
import requests
from flask import current_app

class WeatherService:
    """Servizio meteo - integra il codice originale meteo_api.py"""
    
    def __init__(self):
        self.api_key = current_app.config.get('OPENWEATHER_API_KEY')
        self.base_url = "https://api.openweathermap.org/data/2.5/weather?"
    
    def fetch_weather(self, city):
        """Recupera dati meteo per una città"""
        try:
            url = f"{self.base_url}appid={self.api_key}&q={city}&lang=it"
            response = requests.get(url, timeout=10)
            data = response.json()
            
            if data.get('cod') != 200:
                return {
                    'success': False,
                    'error': data.get('message', 'Città non trovata')
                }
            
            # Elabora dati
            weather_data = self._process_data(data)
            weather_data['success'] = True
            return weather_data
            
        except Exception as e:
            return {
                'success': False,
                'error': f'Errore: {str(e)}'
            }
    
    def _process_data(self, data):
        """Elabora i dati dell'API"""
        # Temperature
        temp_kelvin = data['main']['temp']
        temp_celsius, _ = self.kelvin_to_celsius_fahrenheit(temp_kelvin)
        
        feels_kelvin = data['main']['feels_like']
        feels_celsius, _ = self.kelvin_to_celsius_fahrenheit(feels_kelvin)
        
        return {
            'city_name': data['name'],
            'temperature': round(temp_celsius, 1),
            'feels_like': round(feels_celsius, 1),
            'description': data['weather'][0]['description'].capitalize(),
            'icon': data['weather'][0]['icon'],
            'humidity': data['main']['humidity'],
            'wind_speed': round(data['wind']['speed'], 1),
            'timestamp': dt.datetime.now().strftime("%d/%m/%Y %H:%M")
        }
    
    @staticmethod
    def kelvin_to_celsius_fahrenheit(kelvin):
        """Converte Kelvin a Celsius e Fahrenheit preso da il vecchio meteo_api.py"""
        celsius = kelvin - 273.15
        fahrenheit = celsius * (9 / 5) + 32
        return celsius, fahrenheit
