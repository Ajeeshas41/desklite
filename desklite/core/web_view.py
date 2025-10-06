import webview


def run(app, url: str):
    webview.create_window(
            title=app.settings.APP_NAME,
            url="http://127.0.0.1:5000/",
            width=app.settings.WINDOW_WIDTH,
            height=app.settings.WINDOW_HEIGHT,
            resizable=app.settings.WINDOW_RESIZABLE,
        )

    webview.start(debug=app.debug)