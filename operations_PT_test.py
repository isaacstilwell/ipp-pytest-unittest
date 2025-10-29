import pytest
from UTCalc import NaturalLanguageCalculator

# calc = NaturalLanguageCalculator()

@pytest.fixture
def calc_instance():
    return NaturalLanguageCalculator()

def test_one_plus_one(calc_instance):
    res = calc_instance.solve_equation("one plus one")
    assert res == 2

def test_ten_minus_five(calc_instance):
    res = calc_instance.solve_equation("ten minus five")
    assert res == 5

def test_one_divided_by_three(calc_instance):
    res = calc_instance.solve_equation("one divided by three")
    assert res == pytest.approx(0.333, 0.003)

def test_zero(calc_instance):
    with pytest.raises(ValueError):
        calc_instance.solve_equation("zero plus two")

@pytest.mark.parametrize(
	('input_string', 'expected'),
	(
		("one plus one", 2),
		("ten minus five", 5),
		("seven plus two", 9),
		("the result of four plus one, minus five", 0),
		("six times five minus the result of nine times two", 12),
		("the result of ten plus three, minus the result of one plus seven", 5),
		("The result of three times three, divided by two", 4.5)
	)
)
def test_expression(calc_instance, input_string, expected):
    res = calc_instance.solve_equation(input_string)
    assert res == expected