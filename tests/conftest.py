# SPDX-License-Identifier: GPL-3.0-only
"""Shared, session-scoped geometry fixtures (the full CAD build is the slow part)."""
from __future__ import annotations

import pytest
from build123d import Compound

from rsl_10s_mkii.body import build_instances
from rsl_10s_mkii.fit import check_rsl
from rsl_10s_mkii.params import SPEC


@pytest.fixture(scope="session")
def rsl_instances():
    return build_instances(SPEC, include_grille=True)


@pytest.fixture(scope="session")
def base_instances(rsl_instances):
    return [inst for inst in rsl_instances if inst.group != "grille"]


@pytest.fixture(scope="session")
def by_group(rsl_instances):
    groups: dict[str, list] = {}
    for inst in rsl_instances:
        groups.setdefault(inst.group, []).append(inst)
    return groups


@pytest.fixture(scope="session")
def grille_assembly(rsl_instances):
    return Compound(
        children=[inst.body for inst in rsl_instances],
        label="rsl-speedwoofer-10s-mkii-with-grille",
    )


@pytest.fixture(scope="session")
def fit_report(rsl_instances):
    return check_rsl(SPEC, instances=rsl_instances)
