# Saved GROMACS parameter files

These are the saved GROMACS parameter (`.mdp`) files: one energy minimisation, six equilibration steps and one production file. The files in the twelve system folders on the author's drive are byte-identical, so a single set is deposited here.

**These files are saved settings, not a record of what was executed.** The executed production logs differ from the saved production file for some systems (for example, a 2 fs time step for five systems, and different saved-frame spacing for two). The executed settings for each system are listed in Supplementary Table S2 of the manuscript and in `data/evidence/production_settings.json`. Use those, not this folder, to describe a given trajectory.

| File | Stage |
|---|---|
| `step6.0_minimization.mdp` | Energy minimisation |
| `step6.1_equilibration.mdp` to `step6.6_equilibration.mdp` | Six-stage equilibration |
| `step7_production.mdp` | Saved production file (303.15 K, semi-isotropic C-rescale pressure coupling, `dt` = 0.004 ps, `nsteps` = 250000) |

The systems are listed in `data/derived/`. Topologies and trajectories are not deposited (see `docs/REPRODUCIBILITY.md`).
