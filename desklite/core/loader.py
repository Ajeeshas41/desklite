import importlib
import os
import sys
import traceback
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from .views import index


def load_installed_apps(installed_apps):
    """
    Returns list of tuples: (blueprint, url_prefix)
    """
    result = []
    for app_path in installed_apps:
        module = importlib.import_module(app_path + ".urls")
        bp = getattr(module, "bp", None)
        if bp:
            prefix = "/" + bp.name
            result.append((bp, prefix))
    return result


def register_apps(app: Flask, db: SQLAlchemy):
    """
    Register all apps listed in settings.INSTALLED_APPS:
    - Imports their models (to register with SQLAlchemy)
    - Registers their Flask blueprints (from urls.py)
    """
    settings = app.settings

    project_root = os.getcwd()
    apps_path = os.path.join(project_root, "apps")

    # Ensure Python can import packages from apps folder
    if apps_path not in sys.path:
        sys.path.insert(0, apps_path)

    entry_app = getattr(settings, "ENTRY_APP", None)
    installed_apps = getattr(settings, "INSTALLED_APPS", [])

    if not installed_apps:
        app.add_url_rule("/", view_func=index)

    for app_name in installed_apps:
        # 1️⃣ Load models.py if exists

        if not entry_app:
            entry_app = installed_apps[0]

        try:
            importlib.import_module(f"{app_name}.models")
        except ModuleNotFoundError:
            pass
        except Exception:
            print(f"[DeskLite] Failed to import models for {app_name}")
            traceback.print_exc()

        # 2️⃣ Register blueprint if urls.py defines bp
        try:
            urls_module = importlib.import_module(f"{app_name}.urls")
            bp = getattr(urls_module, "bp", None)
            if bp:
                if entry_app and app_name == entry_app:
                    prefix = None
                    print(f"[DeskLite] '{app_name}' is the ENTRY_APP (mounted at /)")
                else:
                    prefix = "/" + bp.name

                app.register_blueprint(bp, url_prefix=prefix)
                print(f"[DeskLite] Registered blueprint for {app_name}")
        except ModuleNotFoundError:
            pass
        except Exception:
            print(f"[DeskLite] Failed to register blueprint for {app_name}")
            traceback.print_exc()

    # 3️⃣ Create tables if allowed
    if getattr(settings, "AUTO_CREATE_TABLES", False):
        with app.app_context():
            db.create_all()
            print("Database tables created for %s." % settings.APP_NAME)
