from functools import wraps
from flask import request, jsonify, g, current_app

<<<<<<< HEAD

=======
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
def cors_middleware():
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if request.method == 'OPTIONS':
                response = jsonify()
            else:
                response = fn(*args, **kwargs)

            response.headers.add('Access-Control-Allow-Origin', '*')
            response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
            response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
            return response

        return wrapper

    return decorator