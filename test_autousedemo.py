import pytest


@pytest.fixture(autouse=True)
def pre_post_steps():
    print("My test suite has started for ETL testing...")
    yield
    print("My test suite has completed for ETL testing...")



def test_compare_2_numbers_1():
    print("Test case 1 started...")
    assert 1==1,"mismatched data"
    print("Test case 1 completed...")


def test_compare_2_numbers_2():
    print("Test case 2 started...")
    assert 1==1,"mismatched data"
    print("Test case 2 completed...")