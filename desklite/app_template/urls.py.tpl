from flask import Blueprint
from . import views

bp = Blueprint(
    "{{ app_name }}", __name__, template_folder="templates", static_folder="static"
)
bp.add_url_rule("/", view_func=views.index)