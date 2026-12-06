from datetime import datetime

from person import Person


class Employee(Person):
    def __init__(self, name, email, password, address, salary):
        super().__init__(name, email, password, address)
        self.set_salary(salary)              # private (set via setter)
        self._working_hours = 0.0         # protected
        self._checkin_time = None

    def get_salary(self):
        return self.__salary

    def set_salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = value

    def get_working_hours(self):
        return self._working_hours

    def set_working_hours(self, value):
        if value < 0:
            raise ValueError("Working hours cannot be negative.")
        self._working_hours = value

    def increase_salary(self, percentage):
        """Increases the salary by the given percentage."""
        if percentage < 0:
            raise ValueError("Percentage cannot be negative.")
        self.set_salary(self.get_salary() + self.get_salary() * percentage / 100)

    def checkin(self, time=None):
        """Records the start of the work shift."""
        if self._checkin_time is not None:
            raise RuntimeError(f"{self.name} is already checked in.")
        self._checkin_time = time or datetime.now()

    def checkout(self, time=None):
        """Records the end of the shift and adds the hours to working_hours."""
        if self._checkin_time is None:
            raise RuntimeError(f"{self.name} is not checked in.")
        end = time or datetime.now()
        if end < self._checkin_time:
            raise ValueError("Check-out cannot be earlier than check-in.")
        hours = (end - self._checkin_time).total_seconds() / 3600
        self._working_hours += hours
        self._checkin_time = None
        return hours

    def display_info(self):
        print(f"Employee: {self.name}, {self.get_email()}, "
              f"salary: {self.get_salary():.2f} RSD, hours: {self.get_working_hours():.2f}")


class ContractEmployee(Employee):
    def __init__(self, name, email, password, address, salary, contract_end_date):
        super().__init__(name, email, password, address, salary)
        self.set_contract_end_date(contract_end_date)   # string

    def get_contract_end_date(self):
        return self.__contract_end_date

    def set_contract_end_date(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Contract end date must be a non-empty string.")
        self.__contract_end_date = value

    def display_info(self):
        super().display_info()
        print(f"   Contract ends: {self.get_contract_end_date()}")


class Freelancer(Employee):
    def __init__(self, name, email, password, address, salary, project_count):
        super().__init__(name, email, password, address, salary)
        self.set_project_count(project_count)

    def get_project_count(self):
        return self.__project_count

    def set_project_count(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Project count must be an integer, 0 or greater.")
        self.__project_count = value

    def display_info(self):
        super().display_info()
        print(f"   Number of projects: {self.get_project_count()}")
