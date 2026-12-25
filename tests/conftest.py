import matplotlib

matplotlib.use("Agg")

import pytest  # noqa: E402

from simcheck.corpus import generate_code, generate_essays  # noqa: E402


@pytest.fixture(scope="session")
def essays():
    return generate_essays(seed=123)


@pytest.fixture(scope="session")
def code_items():
    return generate_code(seed=123)
