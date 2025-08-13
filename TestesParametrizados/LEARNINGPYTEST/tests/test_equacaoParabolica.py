import pytest
from functions.equacaoParabolica import is_prime, factorial

# Casos de sucesso
@pytest.mark.parametrize("func, args, expected", [
    (is_prime, (2,), True),
    (is_prime, (17,), True),
    (is_prime, (4,), False),
    (is_prime, (9,), False),
    (is_prime, (1,), False),
    (is_prime, (0,), False),
    (is_prime, (-1,), False),
    (factorial, (0,), 1),    
    (factorial, (5,), 120),  
])
def test_equacao_parabolica_success(func, args, expected):
    assert func(*args) == expected

# Casos de exceção
@pytest.mark.parametrize("func, args, expected_exception", [
    (factorial, (-1,), ValueError),  # Fatorial negativo
])
def test_equacao_parabolica_exception(func, args, expected_exception):
    with pytest.raises(expected_exception):
        func(*args)