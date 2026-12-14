# FreshMart Inventory Tool

A small menu-driven Python program that helps a supermarket manage its
**products, suppliers, stock deliveries, sales and daily reports**.
All data is stored in simple CSV files, so no database is needed.


## 1. Key features

- List, add, search and remove products
- Restock products when a supplier delivers
- Sell products (stock is reduced automatically, every sale is logged)
- Low-stock warning based on a reorder level per product
- Add and list suppliers
- Daily sales report (revenue, top sellers, stock value, reorder list) saved as a text file
- Data is saved automatically after every change

## 2. Files

```
supermarket_inventory/
├── main.py                  # Menu and program start
├── README.md                # This file
├── inventory_app/
│   ├── __init__.py          # Marks the folder as a package
│   ├── product.py           # Product class
│   ├── supplier.py          # Supplier class
│   ├── inventory.py         # Inventory class (stock operations)
│   ├── sales.py             # Sale and SalesManager classes
│   ├── storage.py           # DataStore class (CSV file input/output)
│   └── ui_helpers.py        # Functions for validated user input
└── data/
    ├── products.csv         # Example products
    ├── suppliers.csv        # Example suppliers
    └── sales.csv            # Example sales history
```

## 3. Installation and execution

1. Install **Python 3.8 or newer** (check with `python --version`).
2. Copy or unzip the `supermarket_inventory` folder.
3. Open a terminal in that folder.
4. Start the program:

```
python main.py
```

No extra libraries are needed (only the Python standard library).

## 4. Example usage

```
Loaded 8 products and 3 suppliers.

===== FreshMart Inventory Tool =====
1. List all products
...
Choose an option: 5
SKU code: mlk001
Units to sell: 2
Sold: 2026-12-08 22:15:04  2 x Whole Milk 1L @ 1.19 = 2.38 EUR

Choose an option: 5
SKU code: ban001
Units to sell: 99
Error: Not enough stock for Bananas 1kg: only 8 left.

Choose an option: 6
--- Low stock ---
BAN001   Bananas 1kg              1.79 EUR | stock:    8 | supplier: S01  << LOW STOCK
```

