from typing import Any


def hire(name: str, salary: int, manager: str | None) -> dict[str, Any]:
    return {"name": name, "salary": salary, "manager": manager}


def payroll(staff: list[dict[str, Any]]) -> int:
    return sum(employee["salary"] for employee in staff)


def managers(staff: list[dict[str, Any]]) -> set[str]:
    return {employee["manager"] for employee in staff if employee["manager"] is not None}


def describe(employee: dict[str, Any]) -> str:
    return f"{employee['name']} earns {employee['salary']}"
