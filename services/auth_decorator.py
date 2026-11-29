
from functools import wraps
from inspect import signature

from flask import request

from services.auth_service import AuthService


def require_authentication(method):
    """
    Decorador que valida la autenticación antes de
    ejecutar un método de los recursos de la API.
    """
    method_signature = signature(method)

    @wraps(method)
    def wrapper(*args, **kwargs):
        # Conserva la validación de argumentos del método antes de autenticar.
        method_signature.bind(*args, **kwargs)
        token = request.headers.get("Authorization")

        auth_error = AuthService.authorization_error(token)

        if auth_error is not None:
            return auth_error

        return method(*args, **kwargs)

    return wrapper
