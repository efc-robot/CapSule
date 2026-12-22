# particle-pour-region-classification 0.1.0

[中文](SKILL.md)

Disjoint particle region classification

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/85-sim-pour/audit_desktop85.py) (`classify_particles`) · [Evidence](evidence/validation.json)

## Inputs and units

- particles: N×3 world particle positions (m); bottle_pose: 4×4 bottle-local-to-world rigid transform. Returns boolean masks.

## Preconditions

- Valid finite coordinates, orthogonal rotation and matching fixed bottle/bowl geometry; no explicit finite/shape validation in entry.

## Results and exit conditions

- local=(particles−t)@R; bottle local z strictly 0..0.107 m, radius interpolated at [.006,.025,.072,.092,.101] with [.022,.027,.025,.020,.019] m, radial distance<radius+.002.
- Bowl centre world xy=[.204,.7] m, height=world_z−.7423 strictly .006...085 m; radius interpolated at [.008,.022,.052,.084] with [.027,.040,.060,.071] m; radial<radius and exclude bottle. Returns two length-N bool ndarrays (bottle,bowl).

## Failure modes

- Outside geometry returns false; incompatible shapes may raise NumPy shape/index errors; nonfinite input is not explicitly rejected.

## Offline coverage

- Five synthetic points: overlapping bottle/bowl point belongs to bottle, second to bowl, others outside/base/high all false; empty (0,3) gives two empty masks.

## Untested scope

- Actual PhysX particles, other assets/poses, dynamic contact, fluid reward and task success.

## Strengths

- Mutually exclusive classification for fixed geometry avoids double-counting.

## Limitations

- Empirical envelopes are scene-specific, not a general vessel model; no trajectory or original physics verification.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/sim/particle-pour-region-classification/0.1.0/example.py
python -B -O skills/sim/particle-pour-region-classification/0.1.0/example.py
```
