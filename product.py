import math


class Product:
    def __init__(self, name, price, quantity, description):
        if not name.strip():
            raise ValueError("Product name cannot be empty.")
        self.name = name                  # public
        self.set_price(price)                # private (set via setter)
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be an integer, 0 or greater.")
        self.quantity = quantity          # public
        self._description = description   # protected

    def get_price(self):
        return self.__price

    def set_price(self, value):
        if not math.isfinite(value) or value <= 0:
            raise ValueError("Price must be a positive number.")
        self.__price = value

    def get_description(self):
        return self._description

    def set_description(self, value):
        self._description = value

    def check_quantity(self):
        """Checks whether the available quantity is greater than 10."""
        return self.quantity > 10
