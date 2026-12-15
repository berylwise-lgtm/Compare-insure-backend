from compare_insure.customer import Customer
from compare_insure.policy import InsurancePolicy
import pytest

def test_customers_can_share_policies():

    beryl = Customer("Beryl", "beryl@example.com")
    john = Customer("John", "john@example.com")

    motor = InsurancePolicy(
        "Motor Insurance", "Motor", 5000, "Vehicle protection"
    )

    health = InsurancePolicy(
        "Health Insurance", "Health", 8000, "Medical protection"
    )

    beryl.add_policy(motor)
    beryl.add_policy(health)

    john.add_policy(motor)
    john.add_policy(health)

    assert len(beryl.selected_policies) == 2
    assert len(john.selected_policies) == 2

    assert beryl.selected_policies[0] is john.selected_policies[0]
    assert beryl.selected_policies[1] is john.selected_policies[1]

def test_customer_rejects_empty_name():

        with pytest.raises(ValueError):
         Customer("", "beryl@example.com")
def test_customer_rejects_invalid_email():

    with pytest.raises(ValueError):
        Customer("Beryl", "berylexample.com")
