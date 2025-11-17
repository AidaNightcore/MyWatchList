from functools import wraps
from flask import request, jsonify, g
from flask_jwt_extended import verify_jwt_in_request, get_jwt
from http import HTTPStatus

<<<<<<< HEAD
=======
PUBLIC_ENDPOINTS = {
    'user.get_user',
    'social.get_topics',
    'social.get_replies',
    'people.get_crew_for_title',
    'people.get_workers',
    'media.get_books',
    'media.get_movies',
    'media.get_shows',
    'media.get_seasons',
    'media.get_episodes',
    'media.search_media',
    'media.get_show',
    'media.get_season',
    'media.get_episode',
    'media.get_book',
    'media.lookup_genre',
    'media.lookup_franchise',
    'media.lookup_publisher',
    'media.get_movie',
    'media.get_publisher',
    'media.get_publishers',
    'media.get_franchises',
    'media.get_franchise',
    'media.get_genre',
    'media.get_genres',
    'media.get_all_titles',
    'user.get_profile_picture',
    'user.search_users',
    'watchlist.get_user_watchlist'
}
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

def jwt_required_middleware():
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
<<<<<<< HEAD
=======
            if request.method == 'GET' and request.endpoint in PUBLIC_ENDPOINTS:
                return fn(*args, **kwargs)

>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
            try:
                verify_jwt_in_request()
                jwt_data = get_jwt()
                g.current_user_id = jwt_data['sub']

<<<<<<< HEAD
                if not jwt_data.get('is_active', True):
                    return jsonify({"error": "Account inactive"}), HTTPStatus.FORBIDDEN
=======
                # if not jwt_data.get('is_active', True):
                #     return jsonify({"error": "Account inactive"}), HTTPStatus.FORBIDDEN
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

            except Exception as e:
                return jsonify({
                    "error": "Invalid or missing token",
                    "details": str(e)
                }), HTTPStatus.UNAUTHORIZED

            return fn(*args, **kwargs)

        return wrapper

<<<<<<< HEAD
    return decorator
=======
    return decorator
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
