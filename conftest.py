import pytest
import pandas as pd

@pytest.fixture(scope="function")
def setup():
    print("Pre setup called ..")
    yield
    print("Post setup called ..")

@pytest.fixture(scope="module")
def dbconenction():
    print(" dbconenction- Pre setup called ..")
    yield
    print(" dbconenction - Post setup called ..")

@pytest.fixture(scope="session")
def setup_session():
    print("Pre sesison called ..")
    yield
    print("Post session called ..")


@pytest.fixture(scope="session")
def read_source_data():
    print("Source reading started...")
    df_src = pd.read_csv("Data/emp_src.csv")
    yield df_src
    print("Source reading completed...")

@pytest.fixture(scope="session")
def read_target_data():
    print("Traget reading started...")
    df_tgt = pd.read_csv("Data/emp_tgt.csv")
    yield df_tgt
    print("Tragte reading completed...")

