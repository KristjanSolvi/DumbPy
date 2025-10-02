"""
DumbPy - A Python library for numerical methods implementations.

Version: 0.1.0
Author: Your Name
License: MIT
"""

__version__ = "0.1.0"

# Import all functions from modules
from .root_finding import (
    bisection_method,
    newton_raphson,
    secant_method,
    fixed_point_iteration,
)

from .linear_systems import (
    gaussian_elimination,
    lu_decomposition,
    cholesky_decomposition,
    jacobi_method,
    gauss_seidel,
)

from .interpolation import (
    lagrange_interpolation,
    newton_divided_difference,
    cubic_spline,
    linear_interpolation,
)

from .integration import (
    trapezoidal_rule,
    simpsons_rule,
    monte_carlo_integration,
    gaussian_quadrature,
)

from .differentiation import (
    forward_difference,
    backward_difference,
    central_difference,
    richardson_extrapolation,
)

from .ode_solvers import (
    euler_method,
    runge_kutta_2,
    runge_kutta_4,
    adams_bashforth,
)

from .eigenvalues import (
    power_iteration,
    inverse_power_method,
    qr_algorithm,
)

__all__ = [
    # Root Finding
    "bisection_method",
    "newton_raphson",
    "secant_method",
    "fixed_point_iteration",
    # Linear Systems
    "gaussian_elimination",
    "lu_decomposition",
    "cholesky_decomposition",
    "jacobi_method",
    "gauss_seidel",
    # Interpolation
    "lagrange_interpolation",
    "newton_divided_difference",
    "cubic_spline",
    "linear_interpolation",
    # Integration
    "trapezoidal_rule",
    "simpsons_rule",
    "monte_carlo_integration",
    "gaussian_quadrature",
    # Differentiation
    "forward_difference",
    "backward_difference",
    "central_difference",
    "richardson_extrapolation",
    # ODE Solvers
    "euler_method",
    "runge_kutta_2",
    "runge_kutta_4",
    "adams_bashforth",
    # Eigenvalues
    "power_iteration",
    "inverse_power_method",
    "qr_algorithm",
]

