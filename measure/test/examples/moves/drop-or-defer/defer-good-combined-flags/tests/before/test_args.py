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



@pytest.mark.parametrize(
    ("argv", "expected"),
    [
        (["-vf"], Options(verbose=True, force=True)),
        (["-fv"], Options(verbose=True, force=True)),
        (["-vvv"], Options(verbose=True)),
        (["-oout"], Options(output="out")),
        (["-ofv"], Options(output="fv")),
        (["-vfo", "out"], Options(verbose=True, force=True, output="out")),
        (["-vfoout", "p"], Options(verbose=True, force=True, output="out", paths=["p"])),
        (["-vo", "-f"], Options(verbose=True, output="-f")),
        (["-"], Options()),
        (["a", "-", "b"], Options(paths=["a", "b"])),
    ],
)
def test_d1_flags_may_be_combined_and_a_value_may_follow_o_in_its_argument(argv, expected):
    assert parse(argv) == expected


def test_d1_o_at_the_end_of_a_combined_argument_with_no_value_raises_stop_iteration():
    with pytest.raises(StopIteration):
        parse(["-vo"])
