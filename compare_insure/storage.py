import json
from .policy import InsurancePolicy, MotorPolicy, HealthPolicy, LifePolicy, HomePolicy
from .customer import Customer
from .provider import InsuranceProvider 

def save_data(data, filename):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def load_data(filename):
    with open(filename, "r") as file:
        return json.load(file)


def policy_to_dict(policy):

    if not isinstance(policy, InsurancePolicy):
        raise TypeError("Expected an InsurancePolicy object.")

    data = {
        "name": policy.name,
        "policy_type": policy.policy_type,
        "premium": policy.premium,
        "coverage": policy.coverage
    }

    if isinstance(policy, MotorPolicy):
        data["vehicle_type"] = policy.vehicle_type

    elif isinstance(policy, HealthPolicy):
        data["hospital_limit"] = policy.hospital_limit

    elif isinstance(policy, LifePolicy):
        data["beneficiary"] = policy.beneficiary

    elif isinstance(policy, HomePolicy):
        data["property_type"] = policy.property_type

    return data
def customer_to_dict(customer):
    if not isinstance(customer, Customer):
        raise TypeError("Expected a Customer object.")

    return {
        "name": customer.name,
        "email": customer.email,
        "selected_policies": [
            policy_to_dict(policy)
            for policy in customer.selected_policies
        ]
    }
def provider_to_dict(provider):
    if not isinstance(provider, InsuranceProvider):
        raise TypeError("Expected an InsuranceProvider object.")

    return {
        "name": provider.name,
        "contact_email": provider.contact_email,
        "policies": [
            policy_to_dict(policy)
            for policy in provider.policies
        ]
    }
def save_insurance_data(providers, customers, filename="db.json"):

    provider_data = [
        provider_to_dict(provider) for provider in providers
    ]

    customer_data = [
        customer_to_dict(customer) for customer in customers
    ]

    policies = []

    for provider in provider_data:
        for policy in provider["policies"]:
            if policy not in policies:
                policies.append(policy)

    for customer in customer_data:
        for policy in customer["selected_policies"]:
            if policy not in policies:
                policies.append(policy)

    data = {
        "providers": provider_data,
        "customers": customer_data,
        "policies": policies
    }

    save_data(data, filename)
