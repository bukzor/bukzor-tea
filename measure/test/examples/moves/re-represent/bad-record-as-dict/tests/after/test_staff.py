import pytest

from pkg.staff import describe, hire, managers, payroll


def test_r1_hire_holds_the_three_values():
    ada = hire("Ada", 100, None)
    assert (ada["name"], ada["salary"], ada["manager"]) == ("Ada", 100, None)
    assert hire("Bo", 50, "Ada")["manager"] == "Ada"


def test_r2_payroll_sums_salaries():
    assert payroll([hire("Ada", 100, None), hire("Bo", 50, "Ada")]) == 150
    assert payroll([hire("Ada", 100, None)]) == 100


def test_r2_payroll_of_no_one_is_zero():
    assert payroll([]) == 0


def test_r3_managers_are_the_distinct_names_given():
    staff = [hire("Ada", 100, None), hire("Bo", 50, "Ada"), hire("Cy", 40, "Ada"), hire("Di", 30, "Bo")]
    assert managers(staff) == {"Ada", "Bo"}


def test_r3_no_managers_is_the_empty_set():
    assert managers([hire("Ada", 100, None)]) == set()
    assert managers([]) == set()


def test_r4_describe_names_the_salary():
    assert describe(hire("Ada", 100, None)) == "Ada earns 100"
    assert describe(hire("Bo", 0, "Ada")) == "Bo earns 0"


def test_differs_an_employee_is_a_changeable_dict():
    ada = hire("Ada", 100, None)
    assert ada == {"name": "Ada", "salary": 100, "manager": None}
    ada["salary"] = 200
    assert payroll([ada]) == 200


def test_differs_a_dict_missing_a_key_raises_key_error():
    with pytest.raises(KeyError):
        payroll([{"name": "Ada"}])
    with pytest.raises(KeyError):
        managers([{"name": "Ada"}])
    with pytest.raises(KeyError):
        describe({"name": "Ada"})
