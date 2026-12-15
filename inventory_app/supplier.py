"""Supplier module.

Contains the Supplier class, which stores the contact data of a company
that delivers products to the supermarket.
"""


class Supplier:

    def __init__(self, supplier_id, name, phone, email):
        self.supplier_id = supplier_id.strip().upper()
        
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    def update_contact(self, phone=None, email=None):
    
        if phone:
            self.phone = phone.strip()
        if email:
            self.email = email.strip()

    def matches(self, keyword):
        
        keyword = keyword.lower()
        return (keyword in self.supplier_id.lower()
                or keyword in self.name.lower())

    def to_row(self):
        """Return the supplier as a list so it can be written to CSV."""
        return [self.supplier_id, self.name, self.phone, self.email]

    @classmethod
    def from_row(cls, row):
        """Build a Supplier from one CSV row (a dictionary of text)."""
        return cls(row["supplier_id"], row["name"], row["phone"],
                   row["email"])

    def __str__(self):
        """Return a one line description for printing in tables."""
        return (f"{self.supplier_id:<6} {self.name:<24} "
                f"{self.phone:<16} {self.email}")
