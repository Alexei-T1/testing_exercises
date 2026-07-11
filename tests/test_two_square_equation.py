import math

from functions.level_2.two_square_equation import solve_square_equation


def test__solve_square_equation__discriminant_positive():
    square_coefficient = 2
    linear_coefficient = 8
    const_coefficient = 2
    discriminant = linear_coefficient ** 2 - 4 * square_coefficient * const_coefficient
    root_left = (-linear_coefficient - math.sqrt(discriminant)) / (2 * square_coefficient)
    root_right = (-linear_coefficient + math.sqrt(discriminant)) / (2 * square_coefficient)
    valid_result = (root_left, root_right)

    result = solve_square_equation(square_coefficient, linear_coefficient, const_coefficient)

    assert result == valid_result

def test__solve_square_equation__discriminant_minus():
    square_coefficient = 4
    linear_coefficient = 1
    const_coefficient = 4
    valid_result = (None, None)

    result = solve_square_equation(square_coefficient, linear_coefficient, const_coefficient)

    assert result == valid_result

def test__solve_square_equation__square_coefficient_is_zero_linear_coefficient_not_zero():
    square_coefficient = 0
    linear_coefficient = 8
    const_coefficient = 2
    valid_result = (-const_coefficient / linear_coefficient, None)

    result = solve_square_equation(square_coefficient, linear_coefficient, const_coefficient)

    assert result == valid_result

def test__solve_square_equation__square_coefficient_and_linear_coefficient_is_zero():
    square_coefficient = 0
    linear_coefficient = 0
    const_coefficient = 2
    valid_result = (None, None)

    result = solve_square_equation(square_coefficient, linear_coefficient, const_coefficient)

    assert result == valid_result

