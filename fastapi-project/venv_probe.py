import importlib

for mod in ('typing', 'pydantic'):
    try:
        m = importlib.import_module(mod)
        path = getattr(m, '__file__', '(builtin)')
        print(f"{mod}: {path}")
    except Exception as e:
        print(f"{mod}: import error -> {e}")
