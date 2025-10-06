import os
import shutil
import glob
import click
from desklite.core import server, desktop
from desklite.core.database import db


@click.group()
def cli():
    """DeskLite command-line interface."""
    pass


@cli.command()
def run():
    """Run the DeskLite application."""
    app = server.create_flask_app()
    if app.settings.AUTO_CREATE_TABLES:
        with app.app_context():
            db.create_all()
    desktop.launch(app)


@cli.command()
@click.argument("project_name")
def startproject(project_name):
    """Create a new DeskLite project."""
    # If project_name is ".", use current directory
    if project_name == ".":
        target_dir = os.getcwd()
        project_name_actual = os.path.basename(target_dir)
        # Warn if directory is not empty
        if os.listdir(target_dir):
            click.confirm(
                f"⚠️ The current directory '{target_dir}' is not empty. Continue and overwrite files?",
                abort=True,
            )
    else:
        target_dir = os.path.join(os.getcwd(), project_name)
        project_name_actual = project_name
        if os.path.exists(target_dir) and os.listdir(target_dir):
            click.echo(
                f"Error: Directory '{target_dir}' already exists and is not empty"
            )
            return
    create_project(project_name_actual, target_dir)

    click.echo(f"✅ Project '{project_name_actual}' created.")


@cli.command()
@click.argument("app_name")
def startapp(app_name):
    """Create a new DeskLite app inside 'apps/'."""
    if not app_name:
        click.echo("❌ Please provide a valid app name.")
        return
    create_app(app_name)
    click.echo(f"✅ App '{app_name}' created inside 'apps/' folder.")


def create_project(project_name: str, target_dir: str):
    base_dir = os.path.dirname(__file__)
    template_dir = os.path.join(base_dir, "project_template")

    if not os.path.exists(target_dir):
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


if __name__ == "__main__":
    cli()
