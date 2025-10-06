from flask import render_template


def index():
    return render_template("{{ app_name }}/index.html")