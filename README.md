# DumbPy

A Python library for numerical methods implementations.

## Overview

DumbPy is a comprehensive numerical methods library that provides implementations of various algorithms for:

- Root finding
- Linear systems solving
- Interpolation
- Numerical integration
- Numerical differentiation
- Ordinary differential equations (ODEs)
- Eigenvalue problems

## Installation

### From Source (Development Mode)

```bash
# Clone the repository
git clone https://github.com/yourusername/DumbPy.git
cd DumbPy

# Install in editable mode
pip install -e .
```

### Dependencies

- Python >= 3.8

## Quick Start

````python
import DumbPy as dp

## Modules

### Root Finding (`DumbPy.root_finding`)

- `bisection_method()` - Find roots using bisection
- `newton_raphson()` - Newton-Raphson method
- `secant_method()` - Secant method
- `fixed_point_iteration()` - Fixed-point iteration

### Linear Systems (`DumbPy.linear_systems`)

- `gaussian_elimination()` - Direct solver
- `lu_decomposition()` - LU factorization
- `cholesky_decomposition()` - Cholesky factorization
- `jacobi_method()` - Iterative Jacobi solver
- `gauss_seidel()` - Iterative Gauss-Seidel solver

### Interpolation (`DumbPy.interpolation`)

- `lagrange_interpolation()` - Lagrange polynomial
- `newton_divided_difference()` - Newton's divided difference
- `cubic_spline()` - Cubic spline interpolation
- `linear_interpolation()` - Piecewise linear interpolation

### Integration (`DumbPy.integration`)

- `trapezoidal_rule()` - Trapezoidal quadrature
- `simpsons_rule()` - Simpson's rule
- `monte_carlo_integration()` - Monte Carlo integration
- `gaussian_quadrature()` - Gaussian quadrature

### Differentiation (`DumbPy.differentiation`)

- `forward_difference()` - Forward finite difference
- `backward_difference()` - Backward finite difference
- `central_difference()` - Central finite difference
- `richardson_extrapolation()` - Richardson extrapolation

### ODE Solvers (`DumbPy.ode_solvers`)

- `euler_method()` - Euler's method
- `runge_kutta_2()` - 2nd-order Runge-Kutta
- `runge_kutta_4()` - 4th-order Runge-Kutta (RK4)
- `adams_bashforth()` - Adams-Bashforth method

### Eigenvalue Problems (`DumbPy.eigenvalues`)

- `power_iteration()` - Power iteration method
- `inverse_power_method()` - Inverse power method
- `qr_algorithm()` - QR algorithm

## Development

### Running Tests

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run tests with coverage
pytest --cov=DumbPy --cov-report=html
````

### Project Structure

```
DumbPy/
├── DumbPy/              # Main package
│   ├── __init__.py
│   ├── root_finding.py
│   ├── linear_systems.py
│   ├── interpolation.py
│   ├── integration.py
│   ├── differentiation.py
│   ├── ode_solvers.py
│   └── eigenvalues.py
├── tests/               # Test suite
│   └── test_*.py
├── pyproject.toml       # Package configuration
├── requirements.txt     # Dependencies
└── README.md           # This file
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Roadmap

- [ ] Implement all core numerical methods
- [ ] Add comprehensive test coverage
- [ ] Add examples and tutorials
- [ ] Performance optimization
- [ ] Documentation with Sphinx
- [ ] Add visualization utilities
- [ ] Support for sparse matrices
- [ ] Parallel computation support

## Version History

### 0.1.0 (Current)

- Initial package structure
- Function signatures and docstrings
- Test framework setup

## Author

Kristján Sölvi Örnólfsson - kristjansolvi03@gmail.com
Þorvarður Snær Örnólfsson - thorvardur.ornolfsson@gmail.com

## Acknowledgments

- Inspired by NumPy
- Based on standard numerical analysis textbooks
