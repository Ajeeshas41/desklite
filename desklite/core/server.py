from flask import Flask, current_app
from desklite.core.loader import register_apps
from desklite.core.htmx import attach_htmx
from desklite.core.database import db

from desklite.core.settings_loader import load_settings
from desklite.core.context import add_project_context, project_context_processor


def create_flask_app():
    settings = load_settings()
    app = Flask(__name__)
    app.settings = settings
    app.config.from_object(settings)

    db.init_app(app)

    # Project-level contexts
    add_project_context("APP_NAME", settings.APP_NAME)
    add_project_context("MODE", settings.MODE)
    add_project_context("BASE_CSS", "/static/base.css")
    add_project_context("current_app", lambda: current_app)

    app.context_processor(project_context_processor)

    # Register apps
    register_apps(app=app, db=db)
    # for bp, prefix in load_installed_apps(settings.INSTALLED_APPS):
    #     app.register_blueprint(bp, url_prefix=prefix)

    # HTMX
    app.before_request(attach_htmx)
    app.debug = settings.MODE == "dev"
    return app
