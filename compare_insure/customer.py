from .policy import InsurancePolicy


class Customer:

    def __init__(self, name, email):

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Customer name cannot be empty.")

        if not isinstance(email, str) or "@" not in email:
            raise ValueError("Please provide a valid email address.")

        self.__name = name.strip()
        self.__email = email.strip()
        self.__selected_policies = []

    @property
    def name(self):
        return self.__name

    @property
    def email(self):
        return self.__email

    @property
    def selected_policies(self):
        return self.__selected_policies.copy()

    def add_policy(self, policy):
        if not isinstance(policy, InsurancePolicy):
            raise TypeError("Only InsurancePolicy objects can be added.")

        self.__selected_policies.append(policy)

    def __str__(self):
        return f"Customer: {self.__name}"
