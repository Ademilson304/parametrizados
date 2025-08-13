import pytest
from functions.produto import produto

@pytest.mark.parametrize("a, b, expected", [
    (10, 15, 150),        
    (0.55, 0.25, 0.1375), 
    (-5, 3, -15),         
    (0, 5, 0),            
])
def test_produto(a, b, expected):
    resultado = produto(a, b)
    assert resultado == expected