"""FreshMart Inventory Tool - main program.

Run with:  python main.py
Shows a text menu to manage products, suppliers, sales and reports.
"""

import os
from datetime import datetime

from inventory_app.inventory import Inventory
from inventory_app.product import Product
from inventory_app.sales import SalesManager
from inventory_app.storage import DataStore
from inventory_app.supplier import Supplier
from inventory_app.ui_helpers import (ask_float, ask_int, ask_text,
                                      print_table)

# Folder with the CSV files, placed next to this file so it works anywhere
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def show_menu():
    """Print the main menu."""
    print("\n===== FreshMart Inventory Tool =====")
    print("1. List all products")
    print("2. Add a product")
    print("3. Search products")
    print("4. Restock a product (delivery)")
    print("5. Sell a product")
    print("6. Show low stock products")
    print("7. Add a supplier")
    print("8. List suppliers")
    print("9. Create today's sales report")
    print("10. Remove a product")
    print("0. Save and exit")


def save_all(store, inventory):
    """Write products and suppliers to their CSV files."""
    store.save_products(inventory.products.values())
    store.save_suppliers(inventory.suppliers.values())


def add_product(inventory):
    sku = ask_text("SKU code (e.g. MLK001): ")
    name = ask_text("Name: ")
    price = ask_float("Price in EUR: ")
    quantity = ask_int("Starting stock: ")
    supplier_id = ask_text("Supplier ID: ")
    level = ask_int("Reorder level: ")
    # The Product constructor and Inventory.add_product validate the data
    inventory.add_product(Product(sku, name, price, quantity, supplier_id,
                                  level))
    print("Product added.")


def add_supplier(inventory):
    supplier_id = ask_text("Supplier ID (e.g. S10): ")
    name = ask_text("Company name: ")
    phone = ask_text("Phone: ")
    email = ask_text("Email: ")
    inventory.add_supplier(Supplier(supplier_id, name, phone, email))
    print("Supplier added.")


def create_report(sales, store):
    report = sales.build_report()
    print("\n" + report)
    filename = f"report_{datetime.now().strftime('%Y-%m-%d')}.txt"
    path = store.save_report(report, filename)
    print(f"\nReport saved to {path}")


def main():
    """Load the data and run the menu loop until the user exits."""
    store = DataStore(DATA_DIR)
    inventory = Inventory(store.load_products(), store.load_suppliers())
    sales = SalesManager(inventory, store, store.load_sales())
    print(f"Loaded {len(inventory.products)} products and "
          f"{len(inventory.suppliers)} suppliers.")

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        # try/except so a wrong input never crashes the program
        try:
            if choice == "1":
                print_table("All products", inventory.products.values())
            elif choice == "2":
                add_product(inventory)
                save_all(store, inventory)
            elif choice == "3":
                keyword = ask_text("Search for: ")
                print_table("Results", inventory.search_products(keyword))
            elif choice == "4":
                sku = ask_text("SKU code: ")
                amount = ask_int("Units delivered: ", minimum=1)
                product = inventory.restock_product(sku, amount)
                save_all(store, inventory)
                print(f"New stock of {product.name}: {product.quantity}")
            elif choice == "5":
                sku = ask_text("SKU code: ")
                amount = ask_int("Units to sell: ", minimum=1)
                sale = sales.sell(sku, amount)
                save_all(store, inventory)
                print(f"Sold: {sale}")
            elif choice == "6":
                print_table("Low stock", inventory.low_stock_products())
            elif choice == "7":
                add_supplier(inventory)
                save_all(store, inventory)
            elif choice == "8":
                print_table("Suppliers", inventory.suppliers.values())
            elif choice == "9":
                create_report(sales, store)
            elif choice == "10":
                removed = inventory.remove_product(ask_text("SKU code: "))
                save_all(store, inventory)
                print(f"Removed {removed.name}.")
            elif choice == "0":
                save_all(store, inventory)
                print("Data saved. Goodbye!")
                break
            else:
                print("Invalid option, please choose a number from the menu.")
        except ValueError as error:
            # Errors raised by our own validation code
            print(f"Error: {error}")
        except OSError as error:
            # Problems while reading or writing files
            print(f"File problem: {error}")


if __name__ == "__main__":
    main()
