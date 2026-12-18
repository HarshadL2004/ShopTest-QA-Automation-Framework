from src.api.base_api_client import BaseApiClient


class ProductsClient(BaseApiClient):
    def get_all(self):
        return self.get("/products")

    def get_by_id(self, product_id):
        return self.get(f"/products/{product_id}")

    def get_by_category(self, category_id):
        return self.get("/products", params={"by_category": category_id})

    def search(self, query):
        return self.get("/products/search", params={"q": query})

    def get_categories(self):
        return self.get("/categories")