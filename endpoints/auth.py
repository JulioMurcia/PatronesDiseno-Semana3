
from flask import request
from flask_restful import Resource
from services.auth_service import AuthService


class AuthenticationResource(Resource):

    def post(self):
        datos = request.get_json(silent=True) or {}

        token = AuthService.authenticate(
            datos.get("username"),
            datos.get("password")
        )

        if token is None:
            return {"message": "unauthorized"}, 401

        return {"token": token}, 200
