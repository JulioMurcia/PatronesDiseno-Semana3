
class AuthService:
    """Centraliza la autenticación de la API."""

    USERNAME = "student"
    PASSWORD = "desingp"
    TOKEN = "abcd12345"

    @classmethod
    def authenticate(cls, username, password):
        if username == cls.USERNAME and password == cls.PASSWORD:
            return cls.TOKEN
        return None

    @classmethod
    def is_valid_token(cls, token):
        return token == cls.TOKEN

    @classmethod
    def authorization_error(cls, token):
        if not token:
            return {
                "message": "Unauthorized access token not found"
            }, 401

        if not cls.is_valid_token(token):
            return {
                "message": "Unauthorized invalid token"
            }, 401

        return None
