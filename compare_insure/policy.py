
class InsurancePolicy:

    def __init__(self, name, policy_type, premium, coverage):

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Policy name cannot be empty.")

        if not isinstance(premium, (int, float)) or isinstance(premium, bool) or premium <= 0:
            raise ValueError("Premium must be a positive number.")

        if not isinstance(coverage, str) or not coverage.strip():
            raise ValueError("Coverage cannot be empty.")

        self.__name = name.strip()
        self.__policy_type = policy_type
        self.__premium = premium
        self.__coverage = coverage.strip()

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

class MotorPolicy(InsurancePolicy):

    def __init__(self, name, premium, coverage, vehicle_type):
        super().__init__(name, "Motor", premium, coverage)
        self.__vehicle_type = vehicle_type

    @property
    def vehicle_type(self):
        return self.__vehicle_type

class HealthPolicy(InsurancePolicy):

    def __init__(self, name, premium, coverage, hospital_limit):
        super().__init__(name, "Health", premium, coverage)
        self.__hospital_limit = hospital_limit

    @property
    def hospital_limit(self):
        return self.__hospital_limit
class LifePolicy(InsurancePolicy):

    def __init__(self, name, premium, coverage, beneficiary):
        super().__init__(name, "Life", premium, coverage)
        self.__beneficiary = beneficiary

    @property
    def beneficiary(self):
        return self.__beneficiary
class HomePolicy(InsurancePolicy):

    def __init__(self, name, premium, coverage, property_type):
        super().__init__(name, "Home", premium, coverage)
        self.__property_type = property_type

    @property
    def property_type(self):
        return self.__property_type
