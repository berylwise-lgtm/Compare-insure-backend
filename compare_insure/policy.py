class InsurancePolicy:

    def __init__(self, name, policy_type, premium, coverage):
        self.__name = name
        self.__policy_type = policy_type
        self.__premium = premium
        self.__coverage = coverage
    @property
    def name(self):
        return self.__name

    @property
    def policy_type(self):
        return self.__policy_type

    @property
    def premium(self):
        return self.__premium

    @property
    def coverage(self):
        return self.__coverage
    def __str__(self):
        return f"{self.__name} - Ksh {self.__premium:,.2f}"
