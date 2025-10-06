import os

# Absolute path to the project root
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

APP_NAME = "{{ project_name }}"
# "dev" or "prod"
MODE = "dev"
SQLALCHEMY_DATABASE_URI = "sqlite:///{{ db_name }}.db"
SECRET_KEY = "supersecretkey"
AUTO_CREATE_TABLES = True
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 800
WINDOW_RESIZABLE = True

# EXPLAIN_TEMPLATE_LOADING = True

INSTALLED_APPS = []

# To define an app as the entry point (mounted at "/"), set ENTRY_APP to its name.
# ENTRY_APP =
