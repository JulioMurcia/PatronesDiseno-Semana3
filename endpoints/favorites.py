from flask_restful import Resource, reqparse

from services.auth_decorator import require_authentication
from utils.database_connection import DatabaseConnection


class FavoritesResource(Resource):
    def __init__(self):
        self.db = DatabaseConnection('db.json')
        self.db.connect()

        self.favorites = self.db.get_favorites()

    @require_authentication
    def get(self):
        return self.db.get_favorites(), 200

    @require_authentication
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('user_id', type=int, required=True, help='User ID')
        parser.add_argument('product_id', type=int, required=True, help='Product ID')
        args = parser.parse_args()
        new_favorite = {
            'user_id': args['user_id'],
            'product_id': args['product_id']
        }

        self.db.add_favorite(new_favorite)
        return {'message': 'Product added to favorites', 'favorite': new_favorite}, 201

    @require_authentication
    def delete(self):
        parser = reqparse.RequestParser()
        parser.add_argument('user_id', type=int, required=True, help='User ID')
        parser.add_argument('product_id', type=int, required=True, help='Product ID')

        args = parser.parse_args()
        user_id = args['user_id']
        product_id = args['product_id']

        removed = self.db.remove_favorite(user_id, product_id)

        if not removed:
           return {'message': 'Favorite not found'}, 404

        return {'message': 'Product removed from favorites'}, 200
