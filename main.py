from datetime import datetime, timedelta

from employee import Employee, ContractEmployee, Freelancer
from person import Person
from product import Product
from user import StandardUser

BONUS_PERCENT = 50

products = [
    Product("Laptop", 85000.0, 5, "Laptop with 16GB RAM and 512GB SSD"),
    Product("Mouse", 1800.0, 50, "Wireless optical mouse"),
    Product("Keyboard", 4500.0, 12, "Mechanical keyboard"),
    Product("Monitor", 22000.0, 8, "24-inch Full HD monitor"),
    Product("Headphones", 6500.0, 30, "Bluetooth headphones with microphone"),
]

employees = {
    Employee("Marko Marković", "marko.markovic@firma.rs", "Marko123",
             "Knez Mihailova 10, Beograd", 120000.0),
    Employee("Jelena Jovanović", "jelena.jovanovic@firma.rs", "JelenaJov",
             "Bulevar oslobođenja 5, Novi Sad", 95000.0),
    ContractEmployee("Nikola Nikolić", "nikola@firma.rs", "Nikola123",
                     "Obrenovićeva 2, Niš", 90000.0, "31.12.2027."),
    Freelancer("Sara Savić", "sara@firma.rs", "Sara1234",
               "Glavna 15, Subotica", 80000.0, 3),
}

users = {
    StandardUser("Ana Anić", "ana@mail.com", "Ana12345",
                 "Kralja Petra 3, Niš", "0641234567"),
    StandardUser("Petar Petrović", "petar@mail.com", "Petar555",
                 "Cara Dušana 7, Kragujevac", "0657654321"),
    StandardUser("Milica Milić", "milica@mail.com", "Milic111",
                 "Vojvode Stepe 21, Beograd", "0601112233"),
}

awarded = set()   # employees who have already received a bonus


def load_sample_hours():
    """Initial (sample) working hours, so the ranking has some data."""
    start = datetime(2026, 12, 1, 8, 0)
    for employee, hours in zip(sorted(employees, key=lambda e: e.name), [8, 9.5, 7, 6]):
        employee.checkin(start)
        employee.checkout(start + timedelta(hours=hours))


def read_text(message):
    while True:
        value = input(message).strip()
        if value:
            return value
        print("Input must not be empty.")


def find_by_email(people, email):
    return next((p for p in people if p.email.lower() == email.lower()), None)


def log_in(people):
    email = read_text("Email: ")
    password = read_text("Password: ")
    person = find_by_email(people, email)
    if person and person.check_login(person.email, password):
        print(f"Login successful. Welcome, {person.name}!")
        return person
    print("Login failed!")
    return None


def register_user():
    name = read_text("Full name: ")
    email = read_text("Email: ")
    if not Person.is_valid_email(email):
        print("Email is not valid. Registration cancelled.")
        return
    if find_by_email(users, email):
        print("A user with that email already exists.")
        return
    password = read_text("Password: ")
    address = read_text("Address: ")
    phone = read_text("Phone: ")
    users.add(StandardUser(name, email, password, address, phone))
    print("Registration successful.")


def read_int(message):
    try:
        return int(input(message).strip())
    except ValueError:
        raise ValueError("Enter a whole number.") from None


def show_products():
    print("\n--- Products ---")
    for i, p in enumerate(products, 1):
        stock = "more than 10" if p.check_quantity() else "10 or fewer"
        print(f"{i}. {p.name:<15} {p.price:>10.2f} RSD | "
              f"stock: {p.quantity} ({stock}) | {p.description}")


def shopping():
    user = log_in(users)
    if not user:
        return
    while True:
        show_products()
        choice = input("Product number (0 to finish): ").strip()
        if choice == "0":
            break
        try:
            if not choice.isdecimal():
                raise ValueError("Enter a product number.")
            index = int(choice) - 1
            if not 0 <= index < len(products):
                raise ValueError("No product with that number.")
            quantity = read_int("Quantity: ")
            user.add_product(products[index], quantity)
            print("Added to purchase.")
        except ValueError as error:
            print(f"Error: {error}")
    user.print_receipt()
    user.finish_purchase()
    user.logout()


def work_time():
    employee = log_in(employees)
    if not employee:
        return
    choice = input("1 - start work, 2 - end work: ").strip()
    try:
        if choice == "1":
            employee.checkin()
            print("Start of work recorded.")
        elif choice == "2":
            hours = employee.checkout()
            print(f"Worked: {hours:.4f} h, total: {employee.working_hours:.2f} h")
        else:
            print("Unknown option.")
    except (RuntimeError, ValueError) as error:
        print(f"Error: {error}")
    employee.logout()


def top_employee():
    """Returns the employee with the most working hours."""
    return max(employees, key=lambda e: e.working_hours)


def award_bonus():
    best = top_employee()
    if best.working_hours == 0:
        print("No working hours recorded yet.")
        return
    print("\nEmployee with the most working hours:")
    best.display_info()
    if best in awarded:
        print("This employee has already received a bonus.")
        return
    bonus = best.salary * BONUS_PERCENT / 100
    awarded.add(best)
    print(f"Bonus ({BONUS_PERCENT}%): {bonus:.2f} RSD")
    print(f"Payout with bonus: {best.salary + bonus:.2f} RSD")


def add_new_product():
    try:
        name = read_text("Name: ")
        if any(p.name.lower() == name.lower() for p in products):
            raise ValueError("A product with that name already exists.")
        try:
            price = float(read_text("Price: ").replace(",", "."))
        except ValueError:
            raise ValueError("Price must be a number.") from None
        quantity = read_int("Quantity: ")
        description = read_text("Description: ")
        products.append(Product(name, price, quantity, description))
        print("Product added.")
    except ValueError as error:
        print(f"Input error: {error}")


def show_people():
    print()
    for person in sorted(employees | users, key=lambda p: p.name):
        person.display_info()


def main():
    load_sample_hours()
    actions = {
        "1": ("Register user", register_user),
        "2": ("Log in and shop (user)", shopping),
        "3": ("Working time (employee)", work_time),
        "4": ("Most working hours and bonus", award_bonus),
        "5": ("Add product", add_new_product),
        "6": ("Show products", show_products),
        "7": ("Show employees and users", show_people),
    }
    while True:
        print("\n===== MENU =====")
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")
        print("0. Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        if choice in actions:
            actions[choice][1]()
        else:
            print("Unknown option.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram interrupted.")
