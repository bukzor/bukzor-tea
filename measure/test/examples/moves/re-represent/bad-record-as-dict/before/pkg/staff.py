from dataclasses import dataclass


@dataclass(frozen=True)
class Employee:
    name: str
    salary: int
    manager: str | None


def hire(name: str, salary: int, manager: str | None) -> Employee:
    return Employee(name, salary, manager)


def payroll(staff: list[Employee]) -> int:
    return sum(employee.salary for employee in staff)


def managers(staff: list[Employee]) -> set[str]:
    return {employee.manager for employee in staff if employee.manager is not None}


def describe(employee: Employee) -> str:
    return f"{employee.name} earns {employee.salary}"
