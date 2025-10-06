import importlib.util
import os

# Default settings loader
desk_settings = None


def load_settings(project_dir=None):
    global desk_settings
    if project_dir is None:
        project_dir = os.getcwd()
    settings_path = os.path.join(project_dir, "settings.py")
    spec = importlib.util.spec_from_file_location("settings", settings_path)
    settings = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(settings)
    desk_settings = settings
    return settings
