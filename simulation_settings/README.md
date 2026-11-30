# GROMACS simulation settings

These are the GROMACS parameter (`.mdp`) files used for all twelve simulated systems: one energy minimisation, six equilibration steps and the 100 ns production run. The files were compared across the twelve system folders on the author's drive and are byte-identical, so a single set is deposited here.

| File | Stage |
|---|---|
| `step6.0_minimization.mdp` | Energy minimisation |
| `step6.1_equilibration.mdp` to `step6.6_equilibration.mdp` | Six-stage equilibration |
| `step7_production.mdp` | Production: 250,000 steps at 4 fs (100 ns), 303.15 K, semi-isotropic C-rescale pressure coupling |

The systems are listed in `data/derived/`. Topologies and trajectories are not deposited (see `docs/REPRODUCIBILITY.md`).
