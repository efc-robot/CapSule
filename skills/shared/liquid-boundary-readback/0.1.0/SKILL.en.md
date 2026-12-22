# liquid-boundary-readback 0.1.0

[中文](SKILL.md)

Verify one unique recorded rigid/fluid boundary and finite particle records. Selected entry is validate_boundary, not compare_readback.

Entry · `skill.py:call(data, step)`

Status · `partial`, `offline-verified`
[Manifest](skill.yaml) · [Entry source](skill.py) · [Archived function](../../../../archive/source/85-sim-pour/liquid_state_audit.py) (`validate_boundary`) · [Evidence](evidence/validation.json)

## Inputs and units

- data: mapping step_idx and fluid_step_idx (one-dimensional step identifiers), fluid_names (nonempty unique sequence or zero-dimensional NumPy JSON value), fluid_i_particles arrays indexed by fluid name order.
- Each particle array is (number of fluid steps, positive particle count,3), coordinates are as recorded by caller, no unit or frame conversion. Optional fluid_i_velocities and task_reward_history are tested for key presence only. step: target exact step identifier convertible to int.

## Preconditions

- Exactly one match for step in each step array, unique fluid identities, nonempty particle axis and finite coordinates for the selected fluid row.

## Return and postconditions

- Returns dict step, rigid_row, fluid_row (0-based row indices), fluid_names, fluid_velocity_recorded, reward_history_recorded and full_original_state_proven=False. Optional flags indicate presence, never validation of the recorded values.

## Failure feedback

- ValueError for wrong step array rank, zero/multiple matches, missing/duplicate fluid identity, invalid particle shape or nonfinite selected boundary. Missing required keys may raise KeyError.

## Verified offline coverage

- Synthetic step 20 resolves rigid row 1 and fluid row 1, one fluid/two particles, optional record flags absent or present. Reject duplicate rigid step, missing fluid step, empty names, zero particles and NaN in selected boundary.

## Untested scope

- Original simulation state, actual rigid/joint values and all particle steps, compare_readback, velocity/reward contents, solver/contact continuity and native success.

## Strengths

- Exact step matching and structural/finite checks without state mutation.

## Limitations

- Only reads one fluid boundary. Rigid row is located but rigid fields are not checked, optional record contents are not checked, and no original physical state equivalence is proven.

## Offline run

From the repository root, use Python 3.12 with requirements-dev.txt and requirements-compute.txt installed. The example constructs synthetic data and explicitly checks the results.

```sh
python -B skills/shared/liquid-boundary-readback/0.1.0/example.py
python -B -O skills/shared/liquid-boundary-readback/0.1.0/example.py
```

The entry checks the public archive SHA-256 through capsule_loader, with scoped module aliases and import paths restored after invocation.
