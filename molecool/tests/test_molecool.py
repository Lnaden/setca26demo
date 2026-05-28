"""
Unit and regression test for the molecool package.
"""

# Import package, test suite, and other packages as needed
import sys
import pytest
import molecool
import numpy as np


def test_mopytestlecool_imported():
    """Sample test, will always pass so long as import statement worked."""
    assert "molecool" in sys.modules

@pytest.mark.xfail(reason="This test is designed to fail")
def test_waffles():
    # raise ValueError()
    pass

def test_calculate_angle():

    r1 = np.array([0, 0, -1])
    r2 = np.array([0, 0, 0])
    r3 = np.array([1, 0, 0])
    angle = molecool.calculate_angle(r1, r2, r3, degrees=True)
    assert angle == 90.0

@pytest.fixture
def methane_molecule():
    symbols = np.array(['C', 'H', 'H', 'H', 'H'])
    coordinates = np.array([
        [1, 1, 1],
        [2.4, 1, 1],
        [-0.4, 1, 1],
        [1, 1, 2.4],
        [1, 1, -0.4],
    ])
    
    return symbols, coordinates

def test_molecular_mass(methane_molecule):
    symbols, _ = methane_molecule
    
    calculated_mass = molecool.calculate_molecular_mass(symbols)

    actual_mass = 16.04

    assert pytest.approx(actual_mass, abs=1e-2) == calculated_mass

from molecool import build_bond_list
from scipy.spatial.distance import cdist  # We'll use this for a few functions later

@pytest.mark.parametrize("max_bond", np.linspace(1, 5, 4))
@pytest.mark.parametrize("min_bond", np.linspace(0, 0.5, 4))
def test_parameterize_combination(methane_molecule, min_bond, max_bond):
    coordinates = methane_molecule[-1]
    distances = cdist(coordinates, coordinates)
    theoretical_bonds = np.sum(
        (max_bond > distances) & (distances > min_bond)) / 2
    bonds = build_bond_list(coordinates, max_bond=max_bond, min_bond=min_bond)
    assert len(bonds) == theoretical_bonds