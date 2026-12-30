import numpy as np
import pytest

from gravityp import BardeenBH, total_intensity


BS = np.linspace(0.05, 10, 100)
NPOINTS = 2000  # Coarse geodesics are enough for these tests


def gaussian_emission(r):
    return np.exp(-(r-3)**2/2)


def intensity(bs_transfer_list, q):
    return total_intensity(BS, bs_transfer_list, gaussian_emission,
                           BardeenBH(q), Npoints=NPOINTS)


@pytest.mark.parametrize("bs_higher", [
    pytest.param(np.array([]), id="no samples"),
    pytest.param(BS, id="no light ray reaches the order"),
])
def test_total_intensity_skips_empty_orders(bs_higher):
    # For q=1.5 all light rays cross the disk at most once
    direct = intensity([BS], q=1.5)
    assert direct.max() > 0
    np.testing.assert_array_equal(
        intensity([BS, bs_higher, bs_higher], q=1.5), direct)


def test_rings_without_photon_sphere_need_full_sampling():
    # BardeenBH(1.) has no photon sphere, but n(b) > 3/4 near b=3.5, so it has
    # a lensed ring that find_rings_list does not find
    direct = intensity([BS], q=1.)
    full = intensity([BS, BS, BS], q=1.)
    assert np.all(full >= direct)
    # Flux ~ sum of I(b)*b, since BS is evenly spaced
    assert np.sum(full*BS) > 1.1*np.sum(direct*BS)
