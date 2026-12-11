
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

# Database extension
db = SQLAlchemy()

# User authentication
login_manager = LoginManager()

# CSRF protection
csrf = CSRFProtect()
