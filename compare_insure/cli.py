from .policy import MotorPolicy, HealthPolicy, LifePolicy, HomePolicy
from .customer import Customer
from .provider import InsuranceProvider
from .storage import save_insurance_data, load_insurance_data

def display_menu():
    print("\n===== COMPARE INSURE =====")
    print("1. Add Insurance Provider")
    print("2. Add Customer")
    print("3. Add Policy")
    print("4. Customer Selects a Policy")
    print("5. View Providers")
    print("6. View Customers")
    print("7. Exit")

def main():
    try:
        providers, customers = load_insurance_data()
    except FileNotFoundError:
        providers, customers = [], []

    while True:
        display_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "7":
             save_insurance_data(providers, customers)
             print("Data saved. Goodbye!")
             break

        elif choice == "1":
            name = input("Enter provider name: ")
            email = input("Enter provider email: ")

            try:
                provider = InsuranceProvider(name, email)
                providers.append(provider)
                print("Insurance provider added successfully.")
            except ValueError as error:
                print(error)

        elif choice == "2":
            name = input("Enter customer name: ")
            email = input("Enter customer email: ")

            try:
                customer = Customer(name, email)
                customers.append(customer)
                print("Customer added successfully.")
            except ValueError as error:
                print(error)

                        
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()