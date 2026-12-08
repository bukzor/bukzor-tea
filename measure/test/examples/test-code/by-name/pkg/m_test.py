from .only_tests_import import in_only_tests_import


def check_m(a: bool) -> int:
    return in_only_tests_import(a) if a else 2
