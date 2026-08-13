import os

class Config:
    #code based on random standards for python.
    #this just gets the variables from the system environment because thats better apparently
    SECRET_KEY = os.environ.get('SECRET_KEY', 'super-secret-password-dont-look')
    DB_HOST = os.environ.get('DB_HOST', 'localhost')
    DB_USER = os.environ.get('DB_USER', 'root')
    DB_PASSWORD = os.environ.get('DB_PASSWORD', '0017')
    DB_NAME = os.environ.get('DB_NAME', 'slinky_db')
