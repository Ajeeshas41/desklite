from threading import Thread
from desklite.core.chrome import run




def launch(flask_app):
    def run_flask():
        flask_app.run(port=5000, debug=flask_app.debug, use_reloader=False)

    Thread(target=run_flask, daemon=True).start()

    process = run(flask_app, url="http://127.0.0.1:5000/")

    if process:
        process.wait()

    print("App closed")
