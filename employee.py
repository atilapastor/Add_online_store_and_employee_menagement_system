from datetime import datetime

from person import Person


class Employee(Person):
    def __init__(self, name, email, password, address, salary):
        super().__init__(name, email, password, address)
        self.salary = salary              # private (via setter)
        self._working_hours = 0.0         # protected
        self._checkin_time = None

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = value

    @property
    def working_hours(self):
        return self._working_hours

    @working_hours.setter
    def working_hours(self, value):
        if value < 0:
            raise ValueError("Working hours cannot be negative.")
        self._working_hours = value

    def increase_salary(self, percentage):
        """Increases the salary by the given percentage."""
        if percentage < 0:
            raise ValueError("Percentage cannot be negative.")
        self.salary += self.salary * percentage / 100

    def checkin(self, time=None):
        """Records the start of working time."""
        if self._checkin_time is not None:
            raise RuntimeError(f"{self.name} is already checked in.")
        self._checkin_time = time or datetime.now()

    def checkout(self, time=None):
        """Records the end of working time and adds the hours to working_hours."""
        if self._checkin_time is None:
            raise RuntimeError(f"{self.name} is not checked in.")
        end = time or datetime.now()
        if end < self._checkin_time:
            raise ValueError("End of work cannot be before the start.")
        hours = (end - self._checkin_time).total_seconds() / 3600
        self._working_hours += hours
        self._checkin_time = None
        return hours

    def display_info(self):
        print(f"Employee: {self.name}, {self.email}, "
              f"salary: {self.salary:.2f} RSD, hours: {self.working_hours:.2f}")


class ContractEmployee(Employee):
    def __init__(self, name, email, password, address, salary, contract_end_date):
        super().__init__(name, email, password, address, salary)
        self.contract_end_date = contract_end_date   # string

    @property
    def contract_end_date(self):
        return self.__contract_end_date

    @contract_end_date.setter
    def contract_end_date(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Contract end date must be text.")
        self.__contract_end_date = value

    def display_info(self):
        super().display_info()
        print(f"Contract ends: {self.contract_end_date}")


class Freelancer(Employee):
    def __init__(self, name, email, password, address, salary, project_count):
        super().__init__(name, email, password, address, salary)
        self.project_count = project_count

    @property
    def project_count(self):
        return self.__project_count

    @project_count.setter
    def project_count(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Project count must be an integer, 0 or greater.")
        self.__project_count = value

    def display_info(self):
        super().display_info()
        print(f"   Number of projects: {self.project_count}")
