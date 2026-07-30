import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'running-text-jwt-secret-key-super-secure-2026-auth')
    DEBUG = os.environ.get('FLASK_DEBUG', 'True') == 'True'
    HOST = os.environ.get('FLASK_HOST', '0.0.0.0')
    PORT = int(os.environ.get('FLASK_PORT', 5000))