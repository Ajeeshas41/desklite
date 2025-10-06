_project_contexts = {}


def add_project_context(key, value):
    _project_contexts[key] = value


def project_context_processor():
    context = {}
    for key, val in _project_contexts.items():
        context[key] = val() if callable(val) else val
    return context


def add_blueprint_context(bp, key, value):
    if not hasattr(bp, "_bp_contexts"):
        bp._bp_contexts = {}

        @bp.app_context_processor
        def _bp_processor():
            ctx = {}
            for k, v in bp._bp_contexts.items():
                ctx[k] = v() if callable(v) else v
            return ctx

    bp._bp_contexts[key] = value
