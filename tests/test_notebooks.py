"""Execute all notebooks of the seminar.

Each test runs on a copy of the ``Notebooks`` folder, so files written by the
notebooks do not end up in the repository. Exercise cells of the form
``# %load path/to/solution.py`` are replaced by the solution before running.
Cells that are expected to fail carry the cell tag ``raises-exception``.
"""

import re
import shutil
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

REPO = Path(__file__).resolve().parents[1]
NOTEBOOK_DIR = REPO / "Notebooks"
NOTEBOOKS = sorted(p.relative_to(NOTEBOOK_DIR).as_posix() for p in NOTEBOOK_DIR.rglob("*.ipynb")
                   if ".ipynb_checkpoints" not in p.parts)

# exercises with gaps ("None #fix this line"), their solutions are tested instead
SKIP = {
    "02_TiGL/exercises/01_geometry_export.ipynb": "exercise with gaps, see solutions",
    "02_TiGL/exercises/02_tigl_and_pythonocc.ipynb": "exercise with gaps, see solutions",
    "02_TiGL/exercises/03_create_aircraft.ipynb": "exercise with gaps, see solutions",
}

# notebooks that need files which are not part of the repository
REQUIRES = {
    "01_TiXI/exercises/engines/exactAircraft.ipynb": "D250-TPLH2-MHEP-2040.xml",
}

LOAD_CELL = re.compile(r"^\s*#\s*%load\s+(\S+)\s*$")


@pytest.fixture(scope="session")
def notebook_copy(tmp_path_factory):
    target = tmp_path_factory.mktemp("run") / "Notebooks"
    shutil.copytree(NOTEBOOK_DIR, target, ignore=shutil.ignore_patterns(".ipynb_checkpoints"))
    return target


def insert_solutions(nb, folder):
    for cell in nb.cells:
        match = LOAD_CELL.match(cell.source) if cell.cell_type == "code" else None
        if match:
            cell.source = (folder / match.group(1)).read_text(encoding="utf-8")


@pytest.mark.parametrize("name", NOTEBOOKS)
def test_notebook_runs(name, notebook_copy):
    if name in SKIP:
        pytest.skip(SKIP[name])
    path = notebook_copy / name
    required = REQUIRES.get(name)
    if required and not (path.parent / required).exists():
        pytest.skip(f"needs {required}, which is not in the repository")

    nb = nbformat.read(path, as_version=4)
    insert_solutions(nb, path.parent)
    NotebookClient(nb, timeout=600, kernel_name="python3",
                   resources={"metadata": {"path": str(path.parent)}}).execute()


@pytest.mark.parametrize("name", NOTEBOOKS)
def test_notebook_has_no_outputs(name):
    """Notebooks are committed without outputs (clear them before committing)."""
    nb = nbformat.read(NOTEBOOK_DIR / name, as_version=4)
    with_output = [i for i, c in enumerate(nb.cells)
                   if c.cell_type == "code" and (c.outputs or c.execution_count)]
    assert not with_output, f"cells with outputs: {with_output}"
