from flask_restful import Resource, reqparse

from services.auth_decorator import require_authentication
from services.catalog_facade import CategoryResult


class CategoriesResource(Resource):
    def __init__(self, catalog_factory):
        self.catalog = catalog_factory()
        self.parser = reqparse.RequestParser()

    @require_authentication
    def get(self, category_id=None):
        result = self.catalog.find_categories(category_id)
        if result is None:
            return {'message': 'Category not found'}, 404
        return result

    @require_authentication
    def post(self):
        self.parser.add_argument('name', type=str, required=True, help='Name of the category')
        args = self.parser.parse_args()
        result = self.catalog.create_category(args['name'])
        if result is CategoryResult.INVALID_NAME:
            return {'message': 'Category name is required'}, 400
        if result is CategoryResult.ALREADY_EXISTS:
            return {'message': 'Category already exists'}, 400

        return {'message': 'Category added successfully'}, 201

    @require_authentication
    def delete(self):
        self.parser.add_argument(
            'name',
            type=str,
            required=True,
            help='Name of the category'
        )
        args = self.parser.parse_args()
        result = self.catalog.delete_category(args['name'])
        if result is CategoryResult.INVALID_NAME:
            return {'message': 'Category name is required'}, 400
        if result is CategoryResult.NOT_FOUND:
            return {'message': 'Category not found'}, 404

        return {'message': 'Category removed successfully'}, 200
