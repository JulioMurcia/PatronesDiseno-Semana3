from enum import Enum, auto

from utils.database_connection import DatabaseConnection


class CategoryResult(Enum):
    SUCCESS = auto()
    INVALID_NAME = auto()
    ALREADY_EXISTS = auto()
    NOT_FOUND = auto()


class CatalogFacade:
    """Coordina las operaciones de catálogo con una conexión por solicitud."""

    def __init__(self, database: DatabaseConnection):
        self._database = database
        self._database.connect()

    def find_products(self, product_id=None, category=None):
        products = self._database.get_products()
        if category:
            return [
                product for product in products
                if product['category'].lower() == category.lower()
            ]
        if product_id is not None:
            return next((product for product in products if product['id'] == product_id), None)
        return products

    def create_product(self, name, category, price):
        product = {
            'id': len(self._database.get_products()) + 1,
            'name': name,
            'category': category,
            'price': price,
        }
        self._database.add_product(product)
        return product

    def find_categories(self, category_id=None):
        categories = self._database.get_categories()
        if category_id is not None:
            return next((category for category in categories if category['id'] == category_id), None)
        return categories

    def create_category(self, name):
        if not name:
            return CategoryResult.INVALID_NAME

        categories = self._database.get_categories()
        if any(category.get('name') == name for category in categories):
            return CategoryResult.ALREADY_EXISTS

        self._database.add_category({'id': len(categories) + 1, 'name': name})
        return CategoryResult.SUCCESS

    def delete_category(self, name):
        if not name or not name.strip():
            return CategoryResult.INVALID_NAME

        categories = self._database.get_categories()
        if not any(category['name'] == name for category in categories):
            return CategoryResult.NOT_FOUND

        self._database.remove_category(name)
        return CategoryResult.SUCCESS
