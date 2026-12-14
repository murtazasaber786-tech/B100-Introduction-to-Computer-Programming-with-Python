"""Sales module.

Contains the Sale class (one sold line item) and the SalesManager class
(which records sales and creates reports).
"""

from datetime import datetime


class Sale:

    def __init__(self, timestamp, sku, name, quantity, unit_price):

        if quantity <= 0:
            raise ValueError("Quantity of a sale must be at least 1.")
        self.timestamp = timestamp
        self.sku = sku
        self.name = name
        self.quantity = int(quantity)
        self.unit_price = float(unit_price)

    def line_total(self):
        return self.quantity * self.unit_price

    def sale_date(self):
        # The date is the first 10 characters of the timestamp text
        return self.timestamp[:10]

    def to_row(self):
        """Return the sale as a list so it can be written to CSV."""
        return [self.timestamp, self.sku, self.name, self.quantity,
                self.unit_price]

    @classmethod
    def from_row(cls, row):
        """Build a Sale from one CSV row (a dictionary of text)."""
        return cls(row["timestamp"], row["sku"], row["name"],
                   int(row["quantity"]), float(row["unit_price"]))

    def __str__(self):
        """Return a one line description of the sale."""
        return (f"{self.timestamp}  {self.quantity} x {self.name} "
                f"@ {self.unit_price:.2f} = {self.line_total():.2f} EUR")


class SalesManager:

    def __init__(self, inventory, store, sales=None):
        self.inventory = inventory
        self.store = store
        self.sales = list(sales or [])

    def sell(self, sku, quantity):
        # Find the product first
        product = self.inventory.find_product(sku)
        if product is None:
            raise ValueError(f"No product with code {sku.upper()}.")
        # This raises ValueError if there is not enough stock
        product.remove_stock(quantity)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sale = Sale(now, product.sku, product.name, quantity, product.price)
        # Keep it in memory and append it to the sales file
        self.sales.append(sale)
        self.store.append_sale(sale)
        return sale

    def sales_for_date(self, day):
        """Return all sales made on the given day (YYYY-MM-DD)."""
        return [s for s in self.sales if s.sale_date() == day]

    def total_revenue(self, sales=None):
        if sales is None:
            sales = self.sales
        total = 0.0
        for sale in sales:
            total += sale.line_total()
        return total

    def top_sellers(self, count=3, sales=None):
        if sales is None:
            sales = self.sales
        # Count how many units were sold per product name
        units = {}
        for sale in sales:
            units[sale.name] = units.get(sale.name, 0) + sale.quantity
        ranking = sorted(units.items(), key=lambda pair: pair[1],
                         reverse=True)
        return ranking[:count]

    def build_report(self, day=None):
        """Create a text report for one day (default: today)."""
        if day is None:
            day = datetime.now().strftime("%Y-%m-%d")
        day_sales = self.sales_for_date(day)
        lines = [f"FreshMart Sales Report - {day}", "=" * 40]
        if not day_sales:
            lines.append("No sales on this day.")
        else:
            for sale in day_sales:
                lines.append(str(sale))
            lines.append("-" * 40)
            lines.append(f"Revenue: {self.total_revenue(day_sales):.2f} EUR")
            lines.append("Top sellers:")
            for name, units in self.top_sellers(3, day_sales):
                lines.append(f"  {name}: {units} units")
        # Add the current stock value and the reorder list
        lines.append("-" * 40)
        lines.append(f"Stock value: {self.inventory.total_value():.2f} EUR")
        for product in self.inventory.low_stock_products():
            lines.append(f"Reorder needed: {product.name} "
                         f"({product.quantity} left)")
        return "\n".join(lines)
