import pytest

@pytest.fixture
def setup(scope="session"):
    print("Setup Browser")
    return "Successfull"
    
def test_one(setup):
    print("This is the pytest one")
    print(setup)
    
def test_two(setup):
    print("This is the pytest two")
    print(setup)
    
def test_three(setup):
    print("This is the pytest three")
    print(setup)