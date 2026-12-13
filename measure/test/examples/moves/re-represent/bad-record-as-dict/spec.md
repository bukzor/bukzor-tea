# Staff records

Requirements any acceptable variant meets, whatever the type of a record. An
employee has a name, an integer salary and a manager (another employee's name,
or `None`).

- **R1 Hire.** `hire(name, salary, manager)` makes a record holding those
  three values.
- **R2 Payroll.** `payroll(staff)` is the sum of the salaries of a list of
  employees; no one is 0.
- **R3 Managers.** `managers(staff)` is the set of the managers named by a
  list of employees, without `None` and without repeats.
- **R4 Describe.** `describe(employee)` is `<name> earns <salary>`.

## Where the sides differ

- before: an employee is the frozen dataclass `Employee(name, salary,
  manager)`; changing a field raises.
- after: an employee is a dict with the keys `"name"`, `"salary"` and
  `"manager"`, and is changeable. A dict without those keys raises `KeyError`
  from the functions that read them.
