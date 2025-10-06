import webview
from threading import Thread


def launch(flask_app):
    def run_flask():
        flask_app.run(port=5000, debug=flask_app.debug, use_reloader=False)

    Thread(target=run_flask, daemon=True).start()

    webview.create_window(
        title=flask_app.settings.APP_NAME,
        url="http://127.0.0.1:5000/",
        width=flask_app.settings.WINDOW_WIDTH,
        height=flask_app.settings.WINDOW_HEIGHT,
        resizable=flask_app.settings.WINDOW_RESIZABLE,
    )

    webview.start(debug=flask_app.debug)
