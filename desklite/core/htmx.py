from flask import g, request

def attach_htmx():
    """
    Makes request.htmx attribute available like django-htmx.
    """
    request.htmx = None
    if "HX-Request" in request.headers:
        class HX:
            is_htmx = True
        request.htmx = HX()
