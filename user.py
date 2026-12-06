from person import Person


class User(Person):
    def __init__(self, name, email, password, address, phone):
        super().__init__(name, email, password, address)
        self.phone = phone               # public
        self.shopping_history = {}       # public: {Product: quantity} - all purchases
        self.current_purchase = {}       # public: {Product: quantity} - current purchase only

    def add_product(self, product, quantity):
        """Adds a product to the current purchase and history, and reduces stock."""
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")
        if quantity > product.quantity:
            raise ValueError(f"Only {product.quantity} pcs in stock.")
        product.quantity -= quantity
        self.shopping_history[product] = self.shopping_history.get(product, 0) + quantity
        self.current_purchase[product] = self.current_purchase.get(product, 0) + quantity

    def total_spent(self):
        """Total spending over the whole history (used for the discount rate)."""
        return sum(product.price * quantity
                   for product, quantity in self.shopping_history.items())

    def current_total(self):
        """Value of the current purchase (before discount)."""
        return sum(product.price * quantity
                   for product, quantity in self.current_purchase.items())

    def finish_purchase(self):
        """Finishes the current purchase; the history is kept."""
        self.current_purchase.clear()

    def discount_rate(self):
        """A regular user gets no discount."""
        return 0.0

    def calculate_discount(self):
        """Discount on the current purchase; the rate depends on total spending."""
        return self.current_total() * self.discount_rate()

    def total_with_discount(self):
        return self.current_total() - self.calculate_discount()

    def print_receipt(self):
        print(f"\n--- Receipt: {self.name} ---")
        if not self.current_purchase:
            print("No new purchases.")
            return
        for product, quantity in self.current_purchase.items():
            print(f"{product.name:<15} {quantity:>3} x {product.price:>10.2f} "
                  f"= {product.price * quantity:>11.2f}")
        print(f"Total:       {self.current_total():.2f} RSD")
        print(f"Discount ({self.discount_rate():.0%}): {self.calculate_discount():.2f} RSD")
        print(f"To pay:      {self.total_with_discount():.2f} RSD")

    def display_info(self):
        print(f"User: {self.name}, {self.email}, phone: {self.phone}, "
              f"total spent: {self.total_spent():.2f} RSD")


class StandardUser(User):
    """User with a discount: 10% above 10,000, otherwise 5%."""

    def discount_rate(self):
        return 0.10 if self.total_spent() > 10000 else 0.05
