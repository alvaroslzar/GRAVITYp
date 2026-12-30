import pytest

from gravityp import Schwarzschild, transfer_function


@pytest.mark.parametrize("bb", [-3., [-3., 6.]])
def test_transfer_function_rejects_negative_b(bb):
    with pytest.raises(ValueError, match="non-negative"):
        transfer_function(bb, 0, Schwarzschild())
