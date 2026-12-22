# EX001 65 Dual-Arm Tower Simulation · 1.0.0

中文：[SCENE.md](SCENE.md)。

This Scene stores model, configuration, archived trajectory and observation data separately from executable code.

- `models/ex001-g-gripper-usd.tgz`: EX001 dual-arm and G gripper USD/URDF bundle.
- `usd_model/`: entry USD, URDF and geometry, physics, sensor and robot configuration from the replay package.
- `replay/`: MuJoCo scene XML, three tracks, calibration, input/output data and replay recordings.

No executable scripts are stored here. Replay, scene construction, motion planning and analysis code live in versioned `skills/`. MuJoCo replay is kinematic and driven by archived trajectories. Isaac Sim supplies separate physical comparisons.

Status: public technical snapshot; standalone runtime verification pending. See the [asset inventory](../../../../docs/assets/ex001-65-simulation.en.md).

The public model bundle has been sanitized: all 66 URDF mesh references are relative. External mesh files are absent, so the URDF is a reference snapshot. Standalone usd_model/ is the canonical USD copy; identical USD files in the bundle are a portable mirror. New SHA-256: `8f2f2277eb7e378f5a7bd2a4c24d9d32af7b383851b1f1d71cfe313d09fd621f`. Prior digest remains in history.
