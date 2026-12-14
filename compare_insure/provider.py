from .policy import InsurancePolicy


class InsuranceProvider:

    def __init__(self, name, contact_email):
        self.__name = name
        self.__contact_email = contact_email
        self.__policies = []

    @property
    def name(self):
        return self.__name

    @property
    def contact_email(self):
        return self.__contact_email

    @property
    def policies(self):
        return self.__policies.copy()

    def add_policy(self, policy):
        if not isinstance(policy, InsurancePolicy):
            raise TypeError("Only InsurancePolicy objects can be added.")

        self.__policies.append(policy)

    def __str__(self):
        return f"Insurance Provider: {self.__name}"