import pytest
from unittest.mock import patch
from functions.assureInt import get_environment_variable

# Casos de sucesso
@pytest.mark.parametrize("env_dict, var_name, expected", [
    ({"TEST_VAR": "value"}, "TEST_VAR", "value"),
])
def test_get_environment_variable_success(env_dict, var_name, expected):
    with patch.dict("os.environ", env_dict):
        assert get_environment_variable(var_name) == expected

# Casos de exceção
@pytest.mark.parametrize("env_dict, var_name, expected_exception", [
    ({}, "MISSING_VAR", KeyError),
])
def test_get_environment_variable_exception(env_dict, var_name, expected_exception):
    with patch.dict("os.environ", env_dict):
        with pytest.raises(expected_exception):
            get_environment_variable(var_name)