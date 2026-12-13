import pytest
from pkg.args import Options, parse

# The same requirements are tested on both sides below (R1..R5).


def test_r1_v_sets_verbose_and_f_sets_force():
    assert parse(["-v"]) == Options(verbose=True)
    assert parse(["-f"]) == Options(force=True)
    assert parse(["-v", "-f"]) == Options(verbose=True, force=True)
    assert parse(["-f", "-v"]) == Options(verbose=True, force=True)


def test_r2_o_takes_the_next_argument_as_the_output():
    assert parse(["-o", "out"]) == Options(output="out")
    assert parse(["-o", "-v"]) == Options(output="-v")
    assert parse(["-o", "a", "-o", "b"]) == Options(output="b")
    assert parse(["-o", "out", "-v"]) == Options(verbose=True, output="out")


def test_r2_o_with_no_next_argument_raises_stop_iteration():
    with pytest.raises(StopIteration):
        parse(["-o"])
    with pytest.raises(StopIteration):
        parse(["-v", "-o"])


def test_r3_other_arguments_are_paths_in_order():
    assert parse(["a", "b"]) == Options(paths=["a", "b"])
    assert parse(["a", "-v", "b", "-o", "x", "c"]) == Options(verbose=True, output="x", paths=["a", "b", "c"])
    assert parse(["", "x"]) == Options(paths=["", "x"])


@pytest.mark.parametrize("arg", ["-x", "--verbose", "-vx", "-V", "--"])
def test_r4_an_unknown_flag_raises_value_error_naming_it(arg):
    with pytest.raises(ValueError) as error:
        parse([arg])
    assert error.value.args == (arg,)


def test_r4_an_unknown_flag_after_good_ones_still_raises():
    with pytest.raises(ValueError):
        parse(["-v", "a", "-x"])


def test_r5_no_arguments_give_the_defaults_and_a_list_of_their_own():
    assert parse([]) == Options(verbose=False, force=False, output=None, paths=[])
    first, second = parse([]), parse([])
    first.paths.append("a")
    assert second.paths == []



@pytest.mark.parametrize("arg", ["-vf", "-fv", "-vv", "-oout", "-", "-v=1"])
def test_d2_a_combined_flag_a_joined_value_or_a_lone_dash_raises_value_error(arg):
    with pytest.raises(ValueError) as error:
        parse([arg])
    assert error.value.args == (arg,)
