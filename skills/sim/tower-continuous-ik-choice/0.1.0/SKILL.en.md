# tower-continuous-ik-choice 0.1.0

[中文](SKILL.md)

Multi-solution IK continuity selection

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/multisolution.py) (`choose_continuous_candidate`) · [Evidence](evidence/validation.json)

## Inputs and units

- choose_continuous_candidate(planner,goal_tool_poses,current_state,current_q,nearest_legal,limits,diagnose=lambda row:None). planner.ik_solver.config.num_seeds,solve_pose,active_joints_name; goal/current_state native solver objects after world/base conversion, current_q rad; limits supplied to nearest_legal (joint types, URDF/hard/soft bounds).

## Preconditions

- num_seeds=32; actually calls solve_pose(...,return_seeds=32), js_solution.position tensor (1,32,N), success=(1,32), optional feasible same shape; unique joint_names covering active order and current_q length.

## Results and exit conditions

- Filter success and feasible, reorder active names, normalize with nearest_legal (ValueError rejects candidate). Accept max abs delta≤.20rad; sort by (max delta,L2 norm,candidate index); return selected q ndarray. diagnose candidate,accepted,raw,normalized,max_delta,detail or reason.

## Failure modes

- Wrong seed count/shape/names/feasible ValueError; missing result or no continuous legal candidate RuntimeError; solver/callback errors propagate.

## Offline coverage

- Stub 32-seed tensors, reversed names, real nearest_legal (2π representative), candidate2 infeasible excluded, selects [.05,.07]rad; empty feasible set and 16 seeds reject.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual Curobo GPU solver output, target conversion, candidate feasibility and continuous-path collision.

## Strengths

- Retains candidate axis/names and continuity ranking rather than flattening solutions.

## Limitations

- Entry invokes planner.ik_solver.solve_pose, so adapter-required; mock checks candidate consumption only, not IK solving.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/tower-continuous-ik-choice/0.1.0/example.py
python -B -O skills/sim/tower-continuous-ik-choice/0.1.0/example.py
```
