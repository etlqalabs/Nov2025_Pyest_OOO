import pytest



@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.order(4)
def test_Smoke_test1(setup,dbconenction,setup_session):
    print("smoke - test 1 started ")
    assert True,"Mismatched"
    print("smoke - test 1 completed ")

@pytest.mark.smoke
@pytest.mark.order(3)
def test_Smoke_test2(setup,dbconenction,setup_session):
    print("smoke - test 2 started ")
    assert False,"Mismatched"
    print("smoke - test 2 completed ")

@pytest.mark.smoke
@pytest.mark.order(2)
def test_Smoke_test3(setup,dbconenction,setup_session):
    print("smoke - test 3 started ")
    assert False,"Mismatched"
    print("smoke - test 3 completed ")

@pytest.mark.smoke
@pytest.mark.order(1)
def test_Smoke_test4(setup,dbconenction,setup_session):
    print("smoke - test 4 started ")
    assert True,"Mismatched"
    print("smoke - test 4 completed ")
