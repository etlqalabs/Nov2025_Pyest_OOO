import pytest



@pytest.mark.regression
@pytest.mark.xfail
def test_Regression_test1(setup,dbconenction,setup_session):
    print("Regression - test 1 started ")
    assert False,"Mismatched"
    print("Regression - test 1 completed ")


@pytest.mark.regression
@pytest.mark.skip
def test__Regression_test2(setup,dbconenction,setup_session):
    print("Regression - test 2 started ")
    assert True,"Mismatched"
    print("Regression - test 2 completed ")

@pytest.mark.regression
@pytest.mark.smoke
def test__Regression_test3(setup,dbconenction,setup_session):
    print("Regression - test 3 started ")
    assert True,"Mismatched"
    print("Regression - test 3 completed ")
