import os

SECRET_KEY = os.urandom(24)  # Used for session security and CSRF protection

# Replace these values with your actual PostgreSQL credentials
DB_USER = 'postgres'
DB_PASSWORD = 'Janan!1802'
DB_HOST = 'localhost'  # or your remote host
DB_PORT = '5432'       # default PostgreSQL port
DB_NAME = 'Comm_tool'

SQLALCHEMY_DATABASE_URI = f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
SQLALCHEMY_TRACK_MODIFICATIONS = False
