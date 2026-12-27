import random
from unittest.mock import Mock

from random_order.plugin import pytest_addoption


def test_default_seed_preserves_global_random_state():
    parser = Mock()
    state = random.getstate()
    pytest_addoption(parser)
    assert random.getstate() == state


def test_help_message(testdir):
    result = testdir.runpytest(
        "--help",
    )
    result.stdout.fnmatch_lines(
        [
            "pytest-random-order options:",
            "*--random-order-bucket={global,package,module,class,parent,grandparent,none}*",
            "*--random-order-seed=*",
        ]
    )


def test_markers_message(testdir):
    result = testdir.runpytest(
        "--markers",
    )
    result.stdout.fnmatch_lines(
        [
            "*@pytest.mark.random_order(disabled=True): disable reordering*",
        ]
    )
