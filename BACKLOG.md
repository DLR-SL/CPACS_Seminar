# Backlog

## ToolIntegration

The dummy tools and RCE workflows in `ToolIntegration/` were taken over unchanged
when CPACS_Workshop was merged into this repository (December 2026). They still run
(`toolWrapper` test passes with TiXI 3.3.2), but should be reviewed and possibly optimized:

- `wingModifier` writes the CPACS 3.4 element `header/updates/update`; current CPACS
  uses `header/versionInfos` (`Notebooks/05_ToolIntegration` already does this).
- Three dummy tools (`toolWrapper`, `wingInitializer`, `wingModifier`) with different
  structures (`main.py` vs. `run.py`, `cpacsIO`/`toolIO` vs. `ToolInput`/`ToolOutput`).
  Unify them, possibly along the lines of `Notebooks/05_ToolIntegration/aerodynamics_tool.py`.
- Check the RCE workflows (`rceWorkflows/*.wf`) against the current RCE version.
- Consider linking the notebook `Notebooks/05_ToolIntegration` and the RCE examples.
