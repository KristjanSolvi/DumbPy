"""
Unit tests for linear system solvers.
"""

import pytest
import numpy as np
from DumbPy.linear_systems import (
    gaussian_elimination,
    lu_decomposition,
    cholesky_decomposition,
    jacobi_method,
    gauss_seidel,
)


class TestGaussianElimination:
    """Tests for gaussian_elimination function."""

    def test_simple_system(self):
        """Test solving a simple 2x2 system."""
        # TODO: Implement test
        pass

    def test_larger_system(self):
        """Test solving a larger system."""
        # TODO: Implement test
        pass


class TestLUDecomposition:
    """Tests for lu_decomposition function."""

    def test_decomposition_accuracy(self):
        """Test that L @ U equals A."""
        # TODO: Implement test
        pass


class TestCholeskyDecomposition:
    """Tests for cholesky_decomposition function."""

    def test_symmetric_positive_definite(self):
        """Test decomposition of SPD matrix."""
        # TODO: Implement test
        pass


class TestJacobiMethod:
    """Tests for jacobi_method function."""

    def test_convergence(self):
        """Test convergence for diagonally dominant matrix."""
        # TODO: Implement test
        pass


class TestGaussSeidel:
    """Tests for gauss_seidel function."""

    def test_convergence(self):
        """Test convergence for diagonally dominant matrix."""
        # TODO: Implement test
        pass

