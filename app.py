import json

from flask import Flask
from flask_restful import Api

from endpoints.auth import AuthenticationResource
from endpoints.categories import CategoriesResource
from endpoints.favorites import FavoritesResource
from endpoints.products import ProductsResource
from services.catalog_facade import CatalogFacade
from utils.database_connection import DatabaseConnection


CATALOG_DATABASE_PATH = 'db.json'

app = Flask(__name__)
api = Api(app)

with open(CATALOG_DATABASE_PATH, 'r') as file:
    json.load(file)


def create_catalog():
    return CatalogFacade(DatabaseConnection(CATALOG_DATABASE_PATH))


api.add_resource(AuthenticationResource, '/auth')
api.add_resource(
    ProductsResource, '/products', '/products/<int:product_id>',
    resource_class_kwargs={'catalog_factory': create_catalog},
)
api.add_resource(
    CategoriesResource, '/categories', '/categories/<int:category_id>',
    resource_class_kwargs={'catalog_factory': create_catalog},
)
api.add_resource(FavoritesResource, '/favorites')

if __name__ == '__main__':
    app.run(debug=True)
