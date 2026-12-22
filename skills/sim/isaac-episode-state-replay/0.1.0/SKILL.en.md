# isaac-episode-state-replay 0.1.0

[中文](SKILL.md)

Restore archived single-environment state

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/sim/isaaclab/replay.py) (`set_state`) · [Evidence](evidence/validation.json)

## Inputs and units

- env is RobotEnv-like with device, env.scene.reset_to, place_kinematic, env.sim.forward; state nested dict, leaves support .to(device) (original torch tensors with env axis). Pose/joint units inherited from recorded state.

## Preconditions

- Host provides compatible scene, relative state tree and omni.physx interface; entry does not read HDF5 or validate state shape/assets.

## Results and exit conditions

- Recursively move tensor leaves to env.device; then scene.reset_to(state,is_relative=True), env.place_kinematic(state), sim.forward(), get_physx_interface().update_transformations(False,True). Returns None; no replay of recorded actions or trajectory physics.

## Failure modes

- Leaf transfer failure precedes scene writes; subsequent host errors propagate and may leave partly restored state.

## Offline coverage

- Mock tensor/scene/PhysX callbacks reset→place→forward→update, relative=true, flags false/true; transfer refusal adds no callbacks.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual torch/HDF5 states, rendering, rigid bodies and velocities.

## Strengths

- Preserves source call order and relative state semantics.

## Limitations

- Coverage is limited to these synthetic host callbacks, input checks and result contract.
- Original module imports h5py/torch; example provides import stubs and .to callback.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/isaac-episode-state-replay/0.1.0/example.py
python -B -O skills/sim/isaac-episode-state-replay/0.1.0/example.py
```
