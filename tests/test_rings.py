import numpy as np
import pytest

from gravityp import BardeenBH, compute_optimal_array, find_rings_list


def test_find_rings_list_without_photon_sphere():
    assert find_rings_list([], BardeenBH(1.)) == []


@pytest.mark.parametrize("fill", [True, False])
@pytest.mark.parametrize("sampling, expected", [
    ({"Npoints": 11}, np.linspace(0, 10, 11)),
    ({"steps": 0.5}, np.arange(0, 10, 0.5)),
])
def test_optimal_array_without_rings_is_direct_only(sampling, expected, fill):
    direct, lensed, p_ring = compute_optimal_array(
        0, 10, [], joint=False, fill=fill, **sampling)
    np.testing.assert_array_equal(direct, expected)
    assert len(lensed) == len(p_ring) == 0

    joint = compute_optimal_array(0, 10, [], joint=True, fill=fill, **sampling)
    np.testing.assert_array_equal(joint, expected)
