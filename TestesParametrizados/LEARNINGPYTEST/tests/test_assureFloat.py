import pytest
from functions.assureFloat import calculate_average, divide

# Casos de sucesso
@pytest.mark.parametrize("func, args, expected", [
    (calculate_average, ([1, 2, 3, 4],), 2.5), 
    (divide, (10, 2), 5.0),                    
])
def test_assure_float_success(func, args, expected):
    assert func(*args) == expected

# Casos de exceção
@pytest.mark.parametrize("func, args, expected_exception", [
    (calculate_average, ([],), ZeroDivisionError), 
    (divide, (10, 0), ZeroDivisionError),         
])
def test_assure_float_exception(func, args, expected_exception):
    with pytest.raises(expected_exception):
        func(*args)