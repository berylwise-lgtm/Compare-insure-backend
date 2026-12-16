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
                

                        
        
        elif choice == "3":
            print("\nSelect Policy Type:")
            print("1. Motor")
            print("2. Health")
            print("3. Life")
            print("4. Home")

            policy_choice = input("Choose policy type (1-4): ").strip()
            name = input("Enter policy name: ")
            premium = float(input("Enter premium amount: "))
            coverage = input("Enter coverage details: ")
            try:
                if policy_choice == "1":
                    vehicle_type = input("Enter vehicle type: ")
                    policy = MotorPolicy(name, premium, coverage, vehicle_type)

                elif policy_choice == "2":
                    hospital_limit = input("Enter hospital limit: ")
                    policy = HealthPolicy(name, premium, coverage, hospital_limit)

                elif policy_choice == "3":
                    beneficiary = input("Enter beneficiary name: ")
                    policy = LifePolicy(name, premium, coverage, beneficiary)

                elif policy_choice == "4":
                    property_type = input("Enter property type: ")
                    policy = HomePolicy(name, premium, coverage, property_type)

                else:
                    print("Invalid policy type.")
                    continue

            except (ValueError, TypeError) as error:
                print(error)

            if not providers:
                print("Please add an insurance provider first.")
                continue

            for index, provider in enumerate(providers, start=1):
                print(f"{index}. {provider.name}")

            provider_choice = int(input("Choose provider number: "))

            if provider_choice < 1 or provider_choice > len(providers):
                print("Invalid provider selection.")
                continue

            providers[provider_choice - 1].add_policy(policy)
            print("Policy added successfully.")




if __name__ == "__main__":
    main()

