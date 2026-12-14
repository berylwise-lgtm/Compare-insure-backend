from .policy import InsurancePolicy


class Customer:

    def __init__(self, name, email):
        self.__name = name
        self.__email = email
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
