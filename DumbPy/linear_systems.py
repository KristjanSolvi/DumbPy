"""
Linear system solvers for solving Ax = b.

This module contains various numerical methods for solving systems of linear equations.
"""

from typing import Tuple, Optional
import numpy as np
from numpy.typing import NDArray


def gaussian_elimination(
    A: NDArray[np.float64],
    b: NDArray[np.float64]
) -> NDArray[np.float64]:
    """
    Solve the linear system Ax = b using Gaussian elimination.

    Args:
        A: Coefficient matrix of shape (n, n).
        b: Right-hand side vector of shape (n,).

    Returns:
        Solution vector x of shape (n,).

    Raises:
        ValueError: If the matrix is singular or dimensions are incompatible.

    Examples:
        >>> A = np.array([[2, 1], [1, 3]], dtype=float)
        >>> b = np.array([1, 2], dtype=float)
        >>> x = gaussian_elimination(A, b)
    """
    # TODO: Implement Gaussian elimination algorithm
    pass


def lu_decomposition(
    A: NDArray[np.float64]
) -> Tuple[NDArray[np.float64], NDArray[np.float64]]:
    """
    Compute the LU decomposition of matrix A.

    Args:
        A: Input matrix of shape (n, n).

    Returns:
        A tuple containing:
            - L: Lower triangular matrix of shape (n, n).
            - U: Upper triangular matrix of shape (n, n).

    Raises:
        ValueError: If the matrix is singular.

    Examples:
        >>> A = np.array([[4, 3], [6, 3]], dtype=float)
        >>> L, U = lu_decomposition(A)
    """
    # TODO: Implement LU decomposition algorithm
    pass


def cholesky_decomposition(
    A: NDArray[np.float64]
) -> NDArray[np.float64]:
    """
    Compute the Cholesky decomposition of a symmetric positive-definite matrix A.

    Args:
        A: Symmetric positive-definite matrix of shape (n, n).

    Returns:
        Lower triangular matrix L such that A = L @ L.T.

    Raises:
        ValueError: If the matrix is not symmetric positive-definite.

    Examples:
        >>> A = np.array([[4, 2], [2, 3]], dtype=float)
        >>> L = cholesky_decomposition(A)
    """
    # TODO: Implement Cholesky decomposition algorithm
    pass


def jacobi_method(
    A: NDArray[np.float64],
    b: NDArray[np.float64],
    x0: Optional[NDArray[np.float64]] = None,
    tol: float = 1e-6,
    max_iter: int = 1000
) -> Tuple[NDArray[np.float64], int]:
    """
    Solve the linear system Ax = b using the Jacobi iterative method.

    Args:
        A: Coefficient matrix of shape (n, n).
        b: Right-hand side vector of shape (n,).
        x0: Initial guess of shape (n,). If None, uses zero vector.
        tol: Tolerance for convergence (default: 1e-6).
        max_iter: Maximum number of iterations (default: 1000).

    Returns:
        A tuple containing:
            - Solution vector x of shape (n,).
            - Number of iterations performed.

    Raises:
        ValueError: If the method fails to converge or diagonal contains zeros.

    Examples:
        >>> A = np.array([[10, 1], [1, 10]], dtype=float)
        >>> b = np.array([11, 11], dtype=float)
        >>> x, iterations = jacobi_method(A, b)
    """
    # TODO: Implement Jacobi method algorithm
    pass


def gauss_seidel(
    A: NDArray[np.float64],
    b: NDArray[np.float64],
    x0: Optional[NDArray[np.float64]] = None,
    tol: float = 1e-6,
    max_iter: int = 1000
) -> Tuple[NDArray[np.float64], int]:
    """
    Solve the linear system Ax = b using the Gauss-Seidel iterative method.

    Args:
        A: Coefficient matrix of shape (n, n).
        b: Right-hand side vector of shape (n,).
        x0: Initial guess of shape (n,). If None, uses zero vector.
        tol: Tolerance for convergence (default: 1e-6).
        max_iter: Maximum number of iterations (default: 1000).

    Returns:
        A tuple containing:
            - Solution vector x of shape (n,).
            - Number of iterations performed.

    Raises:
        ValueError: If the method fails to converge or diagonal contains zeros.

    Examples:
        >>> A = np.array([[10, 1], [1, 10]], dtype=float)
        >>> b = np.array([11, 11], dtype=float)
        >>> x, iterations = gauss_seidel(A, b)
    """
    # TODO: Implement Gauss-Seidel method algorithm
    pass

