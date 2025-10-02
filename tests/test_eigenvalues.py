"""
Unit tests for eigenvalue methods.
"""

import pytest
import numpy as np
from DumbPy.eigenvalues import (
    power_iteration,
    inverse_power_method,
    qr_algorithm,
)


class TestPowerIteration:
    """Tests for power_iteration function."""

    def test_dominant_eigenvalue(self):
        """Test finding dominant eigenvalue."""
        # TODO: Implement test
        pass

    def test_convergence(self):
        """Test convergence properties."""
        # TODO: Implement test
        pass


class TestInversePowerMethod:
    """Tests for inverse_power_method function."""

    def test_smallest_eigenvalue(self):
        """Test finding smallest eigenvalue."""
        # TODO: Implement test
        pass

    def test_shifted_inverse(self):
        """Test finding eigenvalue near shift parameter."""
        # TODO: Implement test
        pass


class TestQRAlgorithm:
    """Tests for qr_algorithm function."""

    def test_all_eigenvalues(self):
        """Test finding all eigenvalues."""
        # TODO: Implement test
        pass

    def test_symmetric_matrix(self):
        """Test on symmetric matrix."""
        # TODO: Implement test
        pass

