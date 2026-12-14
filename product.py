"""Product module.

Contains the Product class, which represents one item the supermarket sells.
"""


class Product:
    """One item in the supermarket (for example a bottle of milk)."""

    def __init__(self, sku, name, price, quantity, supplier_id,
                 reorder_level=10):

        if price < 0 or quantity < 0 or reorder_level < 0:
            raise ValueError("Price, quantity and reorder level "
                             "cannot be negative.")
        self.sku = sku.strip().upper()
        self.name = name.strip()
        self.price = float(price)
        self.quantity = int(quantity)
        self.supplier_id = supplier_id.strip().upper()
        self.reorder_level = int(reorder_level)

    def is_low_stock(self):
        return self.quantity <= self.reorder_level

    def add_stock(self, amount):
        if amount <= 0:
            raise ValueError("Amount to add must be greater than zero.")
        self.quantity += amount

    def remove_stock(self, amount):
        if amount <= 0:
            raise ValueError("Amount to remove must be greater than zero.")
        if amount > self.quantity:
            raise ValueError(f"Not enough stock for {self.name}: "
                             f"only {self.quantity} left.")
        # Take the sold units out of the stock
        self.quantity -= amount

    def total_value(self):
        """Return the value of all units of this product in stock."""
        return self.price * self.quantity

    def to_row(self):
        # The order must match PRODUCT_FIELDS in storage.py
        return [self.sku, self.name, self.price, self.quantity,
                self.supplier_id, self.reorder_level]

    @classmethod
    def from_row(cls, row):
        return cls(row["sku"], row["name"], float(row["price"]),
                   int(row["quantity"]), row["supplier_id"],
                   int(row["reorder_level"]))

    def __str__(self):
        flag = "  << LOW STOCK" if self.is_low_stock() else ""
        return (f"{self.sku:<8} {self.name:<22} {self.price:>6.2f} EUR "
                f"| stock: {self.quantity:>4} | supplier: "
                f"{self.supplier_id}{flag}")
