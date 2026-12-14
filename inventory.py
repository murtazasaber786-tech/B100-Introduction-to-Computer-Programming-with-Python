"""Inventory module.

Contains the Inventory class, which keeps all products and suppliers in
memory and offers the main stock management operations.
"""


class Inventory:

    def __init__(self, products=None, suppliers=None):
       
        self.products = {}
        self.suppliers = {}
        for supplier in suppliers or []:
            self.suppliers[supplier.supplier_id] = supplier
        for product in products or []:
            self.products[product.sku] = product

    def add_supplier(self, supplier):
        """Register a new supplier."""
        if supplier.supplier_id in self.suppliers:
            raise ValueError(f"Supplier {supplier.supplier_id} "
                             "already exists.")
        self.suppliers[supplier.supplier_id] = supplier

    def find_supplier(self, supplier_id):
        return self.suppliers.get(supplier_id.strip().upper())

    def add_product(self, product):
        if product.sku in self.products:
            raise ValueError(f"Product {product.sku} already exists.")
       
        if product.supplier_id not in self.suppliers:
            raise ValueError(f"Unknown supplier: {product.supplier_id}.")
        self.products[product.sku] = product

    def remove_product(self, sku):
        # Look the product up first so we can give a clear error message
        product = self.find_product(sku)
        if product is None:
            raise ValueError(f"No product with code {sku.upper()}.")
        del self.products[product.sku]
        return product

    def find_product(self, sku):
        return self.products.get(sku.strip().upper())

    def search_products(self, keyword):
        results = []
        keyword = keyword.lower()
        for product in self.products.values():
            in_name = keyword in product.name.lower()
            in_sku = keyword in product.sku.lower()
            if in_name or in_sku:
                results.append(product)
        return results

    def restock_product(self, sku, amount):
        product = self.find_product(sku)
        if product is None:
            raise ValueError(f"No product with code {sku.upper()}.")
        # Product.add_stock checks that the amount is valid
        product.add_stock(amount)
        return product

    def low_stock_products(self):
        """Return a list of products that need to be reordered."""
        return [p for p in self.products.values() if p.is_low_stock()]

    def products_by_supplier(self, supplier_id):
        supplier_id = supplier_id.strip().upper()
        return [p for p in self.products.values()
                if p.supplier_id == supplier_id]

    def total_value(self):
        total = 0.0
        for product in self.products.values():
            total += product.total_value()
        return total
