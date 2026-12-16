"""Refusals of `bin/boxed` that the box tests did not notice missing (a mutation pass, unit 2026-12-16-mutation-box).

[!DRAFT] agent-authored 2026-12-16, unit 2026-12-16-mutation-box, vetoable.

Each one kills a mutant that survived the existing tests: the login margin of the expiry guard,
a tree root that is a file, a tree root that is the repository's `measure/`, and overlay with a
lent git directory. All are refusals before anything is launched, so they need no overlay mount.
"""

from test_boxed_launch import World, login, refused
from test_boxed_launch import pytestmark as pytestmark  # skipped where there is no box
from test_boxed_launch import world as world  # the fixture


def test_the_login_guard_keeps_its_60_seconds_beyond_the_command_s_own_time(world: World):
    # BOXED_SECONDS=900 wants the login to outlast 960 s, not 900 s: a login of 930 s is refused.
    login(world.home, 930)
    done = world.run("echo", "ran", env={"BOXED_SECONDS": "900"})
    assert (done.returncode, done.stdout) == (1, ""), done.stderr
    assert "login expires in" in done.stderr
    login(world.home, 1000)  # outlasts 960 s: launched
    assert world.out("echo", "ran", env={"BOXED_SECONDS": "900"}) == "ran\n"


def test_a_tree_root_that_is_a_file_is_refused_as_not_a_directory(world: World):
    file = world.tree / "notes.txt"
    refused(
        world.run("echo", "ran", args=[str(file), str(world.work)]),
        f"boxed: tree root is not a directory: {file}",
    )


def test_a_tree_that_is_the_repositorys_measure_itself_is_refused(world: World):
    measure = world.repo / "measure"
    (measure / "work").mkdir(parents=True)
    refused(
        world.run(
            "echo", "ran", args=[str(measure), str(measure / "work")], env={"BOXED_OVERLAY": "1"}
        ),
        f"boxed: {measure} holds {world.repo}/measure, which is never shown",
    )


def test_overlay_refuses_a_lent_git_directory_as_it_refuses_a_copy(world: World):
    refused(
        world.run("echo", "ran", env={"BOXED_OVERLAY": "1", "BOXED_GIT": str(world.repo / ".git")}),
        "boxed: BOXED_OVERLAY lends the tree itself; not with BOXED_COPY or BOXED_GIT",
    )
