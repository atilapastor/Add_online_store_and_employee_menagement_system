from abc import ABC, abstractmethod
import re


class Person(ABC):
    """Abstract base class for all people in the system."""

    def __init__(self, name, email, password, address):
        self.name = name              # public
        self._email = email           # protected
        self.__password = password    # private
        self._address = address       # protected
        self.__login = False          # private

    def get_email(self):
        return self._email

    def set_email(self, value):
        if not self.is_valid_email(value):
            raise ValueError("Invalid email address.")
        self._email = value

    def get_password(self):
        """The password is never exposed in plain text."""
        return "********"

    def set_password(self, value):
        if not value:
            raise ValueError("Password cannot be empty.")
        self.__password = value

    def get_address(self):
        return self._address

    def set_address(self, value):
        self._address = value

    def get_login(self):
        return self.__login

    def set_login(self, value):
        self.__login = bool(value)

    @staticmethod
    def is_valid_email(email):
        return re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) is not None

    def check_email(self):
        """Checks whether the email address is valid."""
        return self.is_valid_email(self._email)

    def check_login(self, email, password):
        """Checks credentials; logs the person in if they are correct."""
        if email == self._email and password == self.__password:
            self.__login = True
            return True
        return False

    def logout(self):
        self.__login = False

    @abstractmethod
    def display_info(self):
        """Implemented in subclasses."""
