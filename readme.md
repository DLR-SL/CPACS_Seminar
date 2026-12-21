# CPACS Seminar

This project aims to introduce you to working with CPACS. You can download/clone it and run the [*Jupyter Notebooks*](https://jupyter.org/) on your local PC or you can run it directly in your browser via *Binder*:

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/DLR-SL/CPACS_Seminar/HEAD)

If this does not work:
  - go to [mybinder.org](https://mybinder.org/) 
  - copy `https://github.com/DLR-SL/CPACS_Seminar` into the `GitHub repository name or URL` field
  - click `launch` and get a coffee (it may take a while)...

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
| `HowTos`, `Presentation` | Slides and how-tos |

The notebooks are tested with TiGL 3.5.0 and TiXI 3.3.2 from conda-forge. `Notebooks/helpers.py` contains a display helper and a fix for the 3D viewer of pythonocc-core 7.9.3.

`Notebooks/01_TiXI/exercises/engines/exactAircraft.ipynb` needs the file `D250-TPLH2-MHEP-2040.xml`, which is not part of this repository.

## Setting up a Conda environment and run the examples

It is recommended to use [Conda](https://docs.conda.io) as a Python package and environment manager. Create a new environment from the `environment.yml` file:
```
conda env create -f environment.yml
```

Activate our new python-environment via:
```
conda activate cpacsSeminar
```

Call JupyterLab:
```
jupyter lab
```

You can update your conda environment via:
```
conda env update --file environment.yml --prune
```

A browser should open automatically (if not, copy and paste the URL shown in the conda terminal into your browser). Navigate to the Notebook exercises (`*.ipynb`) and open it.

## Reset local changes

You have practiced a lot and now you want to reset the initial state? The local changes can be overwritten with the current state from GitHub as follows:
```
git fetch
git reset --hard origin/master
```

## Helpful material

### CPACS links
  - [Download](https://cpacs.de/pages/download.html)
  - [GitHub repository](https://github.com/DLR-SL/CPACS)
  - [Documentation](https://cpacs.de/pages/documentation.html)

### Open source XSD viewer
- [XSDDiagram](http://regis.cosnier.free.fr/?page=XSDDiagram)
- [GitHub](https://github.com/dgis/xsddiagram)

### TiXI and TiGL links

- TiXI:
  - [Download](https://github.com/DLR-SC/tixi/wiki/Downloads)
  - [GitHub repository](https://github.com/DLR-SC/tixi)
  - [Documentation](http://tixi.sourceforge.net/Doc/index.html)
  - [Wiki](https://github.com/DLR-SC/tixi/wiki)
  
- TiGL:
  - [Download](https://github.com/DLR-SC/tigl/releases)
  - [Homepage](https://dlr-sc.github.io/tigl/)
  - [GitHub repository](https://github.com/DLR-SC/tigl/)
  - [Documentation](https://dlr-sc.github.io/tigl/doc/latest/index.html)
  - [More examples and tutorials](https://github.com/rainman110/tigl-workshop)
