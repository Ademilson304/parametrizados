import pytest
from functions.soma import soma

@pytest.mark.parametrize("a, b, expected", [
    (10, 15, 25),     
    (0.55, 0.25, 0.8),
    (-5, 3, -2),      
    (0, 0, 0),        
])
def test_soma(a, b, expected):
    resultado = soma(a, b)
    assert resultado == expected