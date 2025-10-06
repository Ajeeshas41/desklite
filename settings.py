import os

# Absolute path to the project root
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

APP_NAME = "MyProject"
MODE = "prod"
SQLALCHEMY_DATABASE_URI = "sqlite:///mydesk_project.db"
SECRET_KEY = "supersecretkey"
AUTO_CREATE_TABLES = True
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 800
WINDOW_RESIZABLE = True

# EXPLAIN_TEMPLATE_LOADING = True

INSTALLED_APPS = ["sample"]
# ENTRY_APP = "apps.sample"
