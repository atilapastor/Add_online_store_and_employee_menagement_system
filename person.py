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

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if not self.is_valid_email(value):
            raise ValueError("Email address is not valid.")
        self._email = value

    @property
    def password(self):
        """The password is never shown in its original form."""
        return "********"

    @password.setter
    def password(self, value):
        if not value:
            raise ValueError("Password must not be empty.")
        self.__password = value

    @property
    def address(self):
        return self._address

    @address.setter
    def address(self, value):
        self._address = value

    @property
    def login(self):
        return self.__login

    @login.setter
    def login(self, value):
        self.__login = bool(value)

    @staticmethod
    def is_valid_email(email):
        return re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) is not None

    def check_email(self):
        """Checks whether the email address is valid."""
        return self.is_valid_email(self._email)

    def check_login(self, email, password):
        """Checks the credentials; if correct, logs the person in."""
        if email == self._email and password == self.__password:
            self.__login = True
            return True
        return False

    def logout(self):
        self.__login = False

    @abstractmethod
    def display_info(self):
        """Implemented in derived classes."""
