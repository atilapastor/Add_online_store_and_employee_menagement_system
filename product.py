import math


class Product:
    def __init__(self, name, price, quantity, description):
        if not name.strip():
            raise ValueError("Product name must not be empty.")
        self.name = name                  # public
        self.price = price                # private (via setter)
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be an integer, 0 or greater.")
        self.quantity = quantity          # public
        self._description = description   # protected

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if not math.isfinite(value) or value <= 0:
            raise ValueError("Price must be a positive number.")
        self.__price = value

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value

    def check_quantity(self):
        """Checks whether the available quantity is greater than 10."""
        return self.quantity > 10
