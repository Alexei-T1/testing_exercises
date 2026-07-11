from email.policy import default
from unittest import result

import pytest

from functions.level_2.three_first import first
from functions.level_2.three_first import NOT_SET

def test__first__items_list_is_not_empty():
    items = [1,2,5,7]
    default = 0
    valid_result = items[0]

    result = first(items, default)

    assert result == valid_result

def test__first__default_not_set():
    items = []
    default = NOT_SET

    with pytest.raises(AttributeError):
        first(items, default)

def test__first__if_default_return():
    items = []
    default = 100
    valid_result = 100

    result = first(items, default)

    assert result == valid_result


