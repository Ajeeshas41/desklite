import os
import sys
import glob
import shutil
from desklite.core import server, desktop
from desklite.core.database import db


def main():
    args = sys.argv[1:]

    if not args or args[0] in ["run", "start"]:
        app = server.create_flask_app()
        if app.settings.AUTO_CREATE_TABLES:
            with app.app_context():
                db.create_all()
        desktop.launch(app)

    elif args[0] == "startproject":
        project_name = args[1] if len(args) > 1 else "mydesk_project"
        create_project(project_name)
        print(f"✅ Project '{project_name}' created.")

    elif args[0] == "startapp":
        app_name = args[1] if len(args) > 1 else "newapp"
        create_app(app_name)
        print(f"✅ App '{app_name}' created inside 'apps/' folder.")

    else:
        print("Usage: desklite [run|startproject <name>|startapp <name>]")


def create_project(project_name: str):

    base_dir = os.path.dirname(__file__)
    template_dir = os.path.join(base_dir, "project_template")
    target_dir = os.path.join(os.getcwd(), project_name)

    if os.path.exists(target_dir):
        print(f"Error: Directory '{target_dir}' already exists")
        return

    os.makedirs(target_dir)

    # Copy and render .tpl files
    tpl_files = glob.glob(os.path.join(template_dir, "*.tpl"))
    for tpl_path in tpl_files:
        filename = os.path.basename(tpl_path).replace(".tpl", "")
        target_path = os.path.join(target_dir, filename)
        with open(tpl_path, "r") as f:
            content = f.read()
        # Placeholder replacement
        content = content.replace("{{ project_name }}", project_name.title())
        content = content.replace(
            "{{ db_name }}", project_name.lower().replace(" ", "_")
        )
        with open(target_path, "w") as f:
            f.write(content)

    # Copy other files and folders (e.g., static, templates, .env)
    for item in os.listdir(template_dir):
        src_path = os.path.join(template_dir, item)
        dst_path = os.path.join(target_dir, item)
        if os.path.isdir(src_path):
            shutil.copytree(src_path, dst_path)
        elif not item.endswith(".tpl"):
            shutil.copy2(src_path, dst_path)

    # Create __init__.py
    with open(os.path.join(target_dir, "__init__.py"), "w") as f:
        f.write("# Project package\n")

    # Copy base.html and base.css to project
    core_templates = os.path.join(base_dir, "core", "templates")
    core_static = os.path.join(base_dir, "core", "static")
    project_templates = os.path.join(target_dir, "templates")
    project_static = os.path.join(target_dir, "static")

    os.makedirs(project_templates, exist_ok=True)
    os.makedirs(project_static, exist_ok=True)

    shutil.copy2(os.path.join(core_templates, "base.html"), project_templates)
    shutil.copy2(os.path.join(core_static, "base.css"), project_static)


def create_app(app_name: str):

    apps_dir = os.path.join(os.getcwd(), "apps")
    if not os.path.exists(apps_dir):
        os.makedirs(apps_dir)
    app_dir = os.path.join(apps_dir, app_name)
    if os.path.exists(app_dir):
        print(f"Error: App '{app_name}' already exists")
        return

    # Create folders
    os.makedirs(os.path.join(app_dir, "templates", app_name))
    os.makedirs(os.path.join(app_dir, "templates", app_name, "partials"))
    os.makedirs(os.path.join(app_dir, "static", app_name))

    # Copy and render .tpl files from app_template
    base_dir = os.path.dirname(__file__)
    template_dir = os.path.join(base_dir, "app_template")
    tpl_files = glob.glob(os.path.join(template_dir, "*.tpl"))
    for tpl_path in tpl_files:
        filename = os.path.basename(tpl_path).replace(".tpl", "")
        target_path = os.path.join(app_dir, filename)
        with open(tpl_path, "r") as f:
            content = f.read()
        content = content.replace("{{ app_name }}", app_name)
        content = content.replace("{{ AppClass }}", app_name.capitalize())
        with open(target_path, "w") as f:
            f.write(content)

    # Create __init__.py
    with open(os.path.join(app_dir, "__init__.py"), "w") as f:
        f.write("# App package\n")

    # Create index.html
    with open(os.path.join(app_dir, "templates", app_name, "index.html"), "w") as f:
        f.write(
            "{% extends 'base.html' %}\n"
            "{% block content %}<h1>Welcome to "
            + app_name.capitalize()
            + "!</h1>{% endblock content %}"
        )
