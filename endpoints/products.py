from flask import request
from flask_restful import Resource, reqparse

from services.auth_decorator import require_authentication


class ProductsResource(Resource):
    def __init__(self, catalog_factory):
        self.catalog = catalog_factory()

    @require_authentication
    def get(self, product_id=None):
        result = self.catalog.find_products(product_id, request.args.get('category'))
        if result is None:
            return {'message': 'Product not found'}, 404
        return result

    @require_authentication
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('name', type=str, required=True, help='Name of the product')
        parser.add_argument('category', type=str, required=True, help='Category of the product')
        parser.add_argument('price', type=float, required=True, help='Price of the product')

        args = parser.parse_args()
        new_product = self.catalog.create_product(args['name'], args['category'], args['price'])
        return {'mensaje': 'Product added', 'product': new_product}, 201
