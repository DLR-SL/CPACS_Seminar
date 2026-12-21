# CPACS Seminar

[![Notebooks](https://github.com/DLR-SL/CPACS_Seminar/actions/workflows/notebooks.yml/badge.svg)](https://github.com/DLR-SL/CPACS_Seminar/actions/workflows/notebooks.yml)
[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/DLR-SL/CPACS_Seminar/HEAD)

Hands-on material for working with [CPACS](https://dlr-sl.github.io/cpacs-website/): [Jupyter notebooks](https://jupyter.org/) that show
how to read and write CPACS files with [TiXI](https://github.com/DLR-SC/tixi), how to build and evaluate the geometry
with [TiGL](https://github.com/DLR-SC/tigl), and how to integrate a tool into a CPACS-based process.

## Contents

| Folder | Content |
|---|---|
| `Notebooks/01_TiXI` | Reading and writing CPACS with TiXI: tutorials (airport data, trajectories) and exercises (engines, range calculation) |
| `Notebooks/02_TiGL` | Geometry with TiGL and pythonocc: basics, exercises 01-03 and their solutions |
| `Notebooks/03_Wing` | Creating and transforming a wing in CPACS |
| `Notebooks/04_LoadApplicationPoints` | Load reference line and load application points |
| `Notebooks/05_ToolIntegration` | Wrapping a simple aerodynamics tool around a CPACS file |
| `Notebooks/Developer` | Developer notes (XML namespaces) |
| `ToolIntegration` | Dummy tools and RCE workflows |
| `Presentation` | Slides |

**Solutions:** In the exercises, cells like `# %load ./resources/solutions/addSection.py` load the solution
when you run them. The TiGL exercises have their own `solutions` folder.

`Notebooks/helpers.py` contains a display function for CPACS configurations and a fix for the 3D viewer of
pythonocc-core 7.9.3. `Notebooks/01_TiXI/exercises/engines/exactAircraft.ipynb` needs the file
`D250-TPLH2-MHEP-2040.xml`, which is not part of this repository.

## Getting started

Get the repository, either with `git clone https://github.com/DLR-SL/CPACS_Seminar.git` or as
[ZIP file](https://github.com/DLR-SL/CPACS_Seminar/archive/refs/heads/master.zip). Then choose one of the
following ways. All of them install TiGL 3.5.0 and TiXI 3.3.2 from [conda-forge](https://conda-forge.org/)
on Windows, Linux and macOS.

### Option 1: pixi (recommended)

Install [pixi](https://pixi.sh/latest/installation/) and run in the repository folder:

```
pixi run lab
```

The first call installs all packages into the local folder `.pixi` (this takes a few minutes), then JupyterLab
opens in your browser. `pixi.lock` pins all versions, so everybody works with the same environment.

### Option 2: conda / mamba

```
conda env create -f environment.yml
conda activate cpacsSeminar
jupyter lab
```

Update an existing environment with `conda env update --file environment.yml --prune`.

### Option 3: Binder (in the browser, nothing to install)

Click the Binder badge above. The first start takes a while. mybinder.org is a free service with limited
resources and is sometimes not available.

## Tests

All notebooks are executed automatically on every change and once a week
([GitHub Actions](https://github.com/DLR-SL/CPACS_Seminar/actions/workflows/notebooks.yml)) on Windows, Linux and
macOS. To run them locally:

```
pixi run test
```

Notebooks are committed without outputs. Clear them in JupyterLab (*Edit → Clear Outputs of All Cells*) before
committing; a test checks this.

## Reset local changes

You have practiced a lot and now you want to go back to the initial state? Overwrite your local changes with
the current state from GitHub:

```
git fetch
git reset --hard origin/master
```

## Helpful material

### CPACS
- [Download](https://dlr-sl.github.io/cpacs-website/pages/get-cpacs.html)
- [GitHub repository](https://github.com/DLR-SL/CPACS)
- [Documentation](https://dlr-sl.github.io/cpacs-website/pages/documentation.html)

### TiXI
- [GitHub repository](https://github.com/DLR-SC/tixi) and [releases](https://github.com/DLR-SC/tixi/wiki/Downloads)
- [Documentation](https://dlr-sc.github.io/tixi/)
- [Wiki](https://github.com/DLR-SC/tixi/wiki)

### TiGL
- [Homepage](https://dlr-sc.github.io/tigl/)
- [GitHub repository](https://github.com/DLR-SC/tigl/) and [releases](https://github.com/DLR-SC/tigl/releases)
- [Documentation](https://dlr-sc.github.io/tigl/doc/latest/index.html)
- [More examples and tutorials](https://github.com/rainman110/tigl-workshop)
