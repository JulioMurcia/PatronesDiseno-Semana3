from flask_restful import Resource, reqparse

from services.auth_decorator import require_authentication
from utils.database_connection import DatabaseConnection

class CategoriesResource(Resource):
    def __init__(self):

        self.db = DatabaseConnection('db.json')
        self.db.connect()

        self.categories_data = self.db.get_categories()
        self.parser = reqparse.RequestParser()

    @require_authentication
    def get(self, category_id=None):
        if category_id is not None:
            category = next((p for p in self.categories_data if p['id'] == category_id), None)
            if category is not None:
                return category
            else:
                return {'message': 'Category not found'}, 404
         
        return self.categories_data 

    @require_authentication
    def post(self):
        self.parser.add_argument('name', type=str, required=True, help='Name of the category')
 
        args = self.parser.parse_args()
        print("*****",args)
        new_category_name = args['name']
        if not new_category_name:
            return {'message': 'Category name is required'}, 400

        categories = self.categories_data
        if any(c.get('name') == new_category_name for c in categories):
            return {'message': 'Category already exists'}, 400

        new_category = {
                'id': len(self.categories_data) + 1,
                'name': new_category_name
        }

        self.categories_data = categories
        self.db.add_category(new_category)

        return {'message': 'Category added successfully'}, 201

    
    @require_authentication
    def delete(self):
        # Obtener el nombre de la categoría
        self.parser.add_argument(
            'name',
            type=str,
            required=True,
            help='Name of the category'
        )

        args = self.parser.parse_args()
        category_name = args['name']

        if not category_name or not category_name.strip():
            return {'message': 'Category name is required'}, 400

        # Verificar que la categoría exista
        category_exists = any(
            cat['name'] == category_name
            for cat in self.categories_data
        )

        if not category_exists:
            return {'message': 'Category not found'}, 404

        # Delegar la eliminación al repositorio
        self.db.remove_category(category_name)

        return {'message': 'Category removed successfully'}, 200
