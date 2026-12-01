"""Shared test set-up: gives each day's tests its own solution.py.

Every day has a file called solution.py, so a plain `import solution` would pick up the wrong day. The `solution`
fixture loads the solution.py that sits next to the test file being run.
"""
import importlib.util

import pytest


@pytest.fixture
def solution(request):
    path = request.path.with_name("solution.py")
    spec = importlib.util.spec_from_file_location(f"{path.parent.name}_solution", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
