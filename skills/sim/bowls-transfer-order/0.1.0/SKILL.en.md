# bowls-transfer-order 0.1.0

[中文](SKILL.md)

Three-bowl transfer-order distance proxy

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/bowls/order_selector.py) (`select_order`) · [Evidence](evidence/validation.json)

## Inputs and units

- object_xy and target_arm_base_xy map labels to common world XY (m); exactly three objects and at least one target arm.

## Preconditions

- All pairs length 2, finite and convertible to float; string label ordering breaks ties.

## Results and exit conditions

- Nearest reference arm per object by (distance,arm label); enumerate bottom, score delivery distances from other source reference arms to bottom as (max,sum,bottom label), choose min. Larger delivery first, tied source label ordering. Returns rule, inputs, reference_arms, candidates, bottom, transfer_plan two [source,support] pairs, arm_choice_is_proxy_only=true, reachability_or_collision_guaranteed=false.

## Failure modes

- ValueError for wrong object/arm count, nonfinite XY or invalid transfer chain.

## Offline coverage

- Objects x=0,.3,.6, arms x=0,.6: bottom bowl1, bowl0→bowl1, bowl2→bowl0, middle tie left; NaN rejected.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual IK, collision, grasp stability and sequence success.

## Strengths

- Deterministic enumeration of three bottoms and transparent scores.

## Limitations

- Distance proxy does not force actual arm choice or establish reach/collision clearance.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/bowls-transfer-order/0.1.0/example.py
python -B -O skills/sim/bowls-transfer-order/0.1.0/example.py
```
