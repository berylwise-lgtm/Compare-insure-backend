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

        policies = []

    for provider in providers:
        for policy in provider.policies:
            if policy not in policies:
                policies.append(policy)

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

            try:
                name = input("Enter policy name: ")
                premium = float(input("Enter premium amount: "))
                coverage = input("Enter coverage details: ")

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
                policies.append(policy)
                print("Policy added successfully.")

            except (ValueError, TypeError) as error:
                print(error)

        elif choice == "4":
            if not customers:
                print("Please add a customer first.")
                continue

            if not policies:
                print("Please add a policy first.")
                continue

            print("\nSelect a Customer:")
            for index, customer in enumerate(customers, start=1):
                print(f"{index}. {customer.name}")

            try:
                customer_choice = int(input("Choose customer number: "))

                if customer_choice < 1 or customer_choice > len(customers):
                    print("Invalid customer selection.")
                    continue

                print("\nSelect a Policy:")
                for index, policy in enumerate(policies, start=1):
                    print(f"{index}. {policy.name} - {policy.policy_type}")

                policy_choice = int(input("Choose policy number: "))

                if policy_choice < 1 or policy_choice > len(policies):
                    print("Invalid policy selection.")
                    continue

                customers[customer_choice - 1].add_policy(
                    policies[policy_choice - 1]
                )

                print("Policy selected successfully.")

            except (ValueError, TypeError) as error:
                print(error)
        elif choice == "5":
            if not providers:
                print("No insurance providers found.")
                continue

            print("\n===== INSURANCE PROVIDERS =====")

            for provider in providers:
                print(f"\nProvider: {provider.name}")
                print(f"Email: {provider.contact_email}")

                print("Policies offered:")
                if not provider.policies:
                    print("No policies available.")
                else:
                    for policy in provider.policies:
                        print(f"  - {policy}")
        elif choice == "6":
            if not customers:
                print("No customers found.")
                continue

            print("\n===== REGISTERED CUSTOMERS =====")

            for customer in customers:
                print(f"\nCustomer: {customer.name}")
                print(f"Email: {customer.email}")

                print("Selected policies:")
                if not customer.selected_policies:
                    print("No policies selected.")
                else:
                    for policy in customer.selected_policies:
                        print(f"  - {policy}")


        else:
            print("Invalid option. Please try again.")
        
                

                        
        
        
if __name__ == "__main__":
    main()

