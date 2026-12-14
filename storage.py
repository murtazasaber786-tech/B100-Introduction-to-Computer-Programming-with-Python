"""Storage module.

Contains the DataStore class, which reads and writes all CSV files.
Keeping file handling in one place makes the other classes simpler.
"""

import csv
import os

from inventory_app.product import Product
from inventory_app.sales import Sale
from inventory_app.supplier import Supplier

# Column names (headers) of the CSV files
PRODUCT_FIELDS = ["sku", "name", "price", "quantity", "supplier_id",
                  "reorder_level"]
SUPPLIER_FIELDS = ["supplier_id", "name", "phone", "email"]
SALE_FIELDS = ["timestamp", "sku", "name", "quantity", "unit_price"]


class DataStore:
    """Loads and saves products, suppliers, sales and reports."""

    def __init__(self, data_dir):
        self.data_dir = data_dir
        self.products_path = os.path.join(data_dir, "products.csv")
        self.suppliers_path = os.path.join(data_dir, "suppliers.csv")
        self.sales_path = os.path.join(data_dir, "sales.csv")

        os.makedirs(data_dir, exist_ok=True)

    def _read_rows(self, path):
        try:
            with open(path, newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))
        except FileNotFoundError:
            # First start: no file yet, so there is simply no data
            return []

    def _write_rows(self, path, fields, rows):
        """Overwrite a CSV file with a header and the given rows."""
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(fields)
            writer.writerows(rows)

    def load_products(self):
        """Return a list of Product objects read from products.csv."""
        products = []
        for row in self._read_rows(self.products_path):
            try:
                products.append(Product.from_row(row))
            except (KeyError, ValueError):
                print(f"Warning: skipped invalid product row: {row}")
        return products

    def save_products(self, products):
        """Write all products to products.csv."""
        rows = [product.to_row() for product in products]
        self._write_rows(self.products_path, PRODUCT_FIELDS, rows)

    def load_suppliers(self):
        """Return a list of Supplier objects read from suppliers.csv."""
        suppliers = []
        for row in self._read_rows(self.suppliers_path):
            try:
                suppliers.append(Supplier.from_row(row))
            except KeyError:
                print(f"Warning: skipped invalid supplier row: {row}")
        return suppliers

    def save_suppliers(self, suppliers):
        """Write all suppliers to suppliers.csv."""
        rows = [supplier.to_row() for supplier in suppliers]
        self._write_rows(self.suppliers_path, SUPPLIER_FIELDS, rows)

    def load_sales(self):
        """Return a list of Sale objects read from sales.csv."""
        sales = []
        for row in self._read_rows(self.sales_path):
            try:
                sales.append(Sale.from_row(row))
            except (KeyError, ValueError):
                print(f"Warning: skipped invalid sale row: {row}")
        return sales

    def append_sale(self, sale):
        """Add one sale to the end of sales.csv."""
        needs_header = (not os.path.exists(self.sales_path)
                        or os.path.getsize(self.sales_path) == 0)
    
        with open(self.sales_path, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if needs_header:
                writer.writerow(SALE_FIELDS)
            writer.writerow(sale.to_row())

    def save_report(self, text, filename):
        path = os.path.join(self.data_dir, filename)
        with open(path, "w", encoding="utf-8") as file:
            file.write(text + "\n")
        return path
