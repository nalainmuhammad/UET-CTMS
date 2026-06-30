import os

# Get the directory where config.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Config:
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Data storage settings - USE ABSOLUTE PATH
    DATA_DIR = os.path.join(BASE_DIR, 'data')
    
    # File paths
    FILES = {
        'users': 'users.json',
        'students': 'students.json',
        'drivers': 'drivers.json',
        'buses': 'buses.json',
        'routes': 'routes.json',
        'assignments': 'assignments.json',
        'schedules': 'schedules.json',
        'feedback': 'feedback.json',
        'attendance': 'attendance.json',
        'emergencies': 'emergencies.json'
    }
    
    # Application settings
    DEBUG = True
    TESTING = False