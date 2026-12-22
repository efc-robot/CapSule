# Environments and dependencies

Chinese: [README.md](README.md).

| Environment | Observed or declared versions | Status |
| --- | --- | --- |
| Archive replay | Python 3.12.7, NumPy 1.26.4, MuJoCo 4.0.1 | Verified; see `requirements-replay.txt` and replay Skill evidence |
| Geometry/compute | NumPy 1.26.4, SciPy 1.13.1, Pillow 10.4.0, OpenCV 4.10.0, threadpoolctl 3.5.0 | Pinned in `requirements-compute.txt` and import-verified; Skill runtime acceptance follows its evidence |
| Isaac Sim/Lab | Python 3.11, Isaac Lab 2.3.2.post1, Isaac Sim 5.1.0, PyTorch 2.7.0, CUDA 12.8 | Upstream constraints; not installed or verified in this audit |
| RoboDojo | Original worker runtime, SharedSkills, geometry and historical data | External dependencies not bundled in full |
| EX001 vendor SDK | SDK 1.0.9 appears in archived run metadata; not imported here | Calling-layer sources only; no hardware connection |

`environments/isaac-sim.constraints.txt` records upstream constraints. It is not a verified lock. Archive replay, the `pixel-error` example, and synthetic-input computations for 27 Skills (11 shared, sixteen real/sim) have documented offline evidence with the pinned repository dependencies and partial maturity. Forty-two host-dependent Skills have offline mock contract examples and retain experimental/adapter-required status. Original planners, perception pipelines and hardware/simulation loops require separate evidence.

Install development, structural and site check dependencies with `pip install -r requirements-dev.txt`. Offline geometry dependencies are in `requirements-compute.txt`. Isaac, RoboDojo and SDK still require approved external runtimes.

See the [usage and dependency guide](../library/USAGE.en.md) and [all-version dependency clues](../library/skill-versions.en.md). Declared dependencies and static imports aid setup; original modules, SDKs, data and dynamically loaded dependencies may require the actual host.
