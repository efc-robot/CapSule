# tower-evidence-packet-check 0.1.0

[中文](SKILL.md)

Check image, depth, encoders and monotone packet evidence at handoff. Extracted validation primitive with explicit calibrated joint limits.

Entry · `skill.py:call(packet, previous=None, *, joint_limits)`

Status · `partial`, `offline-verified`
[Manifest](skill.yaml) · [Entry source](skill.py) · [Archived function](../../../../archive/source/65-real/evidence.py) (`validate_packet`) · [Evidence](evidence/validation.json)

## Inputs and units

- packet: head/left/right uint8 H×W×3 image arrays (original RGB), depth uint16 shape (360,640) in mm, q finite shape (2,6) in radians, grip finite shape (2,) angular aperture reading in radians, arms left/right order.
- If previous is provided, both mappings must contain seq (sequence), stamp and published (original session simulation and elapsed publish seconds respectively; implementation only compares float order).
- joint_limits: finite (2,6) lower and upper rows in rad, lower strictly less than upper per joint.

## Preconditions

- Every frame has 3 channels and sampled standard deviation frame[::8,::8].std() ≥3. Depth has ≥5000 nonzero pixels. q is within lower−.01 and upper+.01 rad inclusive. With previous, each seq/stamp/published must increase strictly.

## Return and postconditions

- Returns None on acceptance. Extraction injects limits instead of importing original robot calibration. No motion, image or coordinate transform, calibration acquisition or packet mutation.

## Failure feedback

- ValueError for malformed calibration limits; Hold(RuntimeError) for invalid camera, insufficient head depth, invalid encoders, joint reading outside calibration or stale sensor packet. Missing keys/wrong object types may propagate errors.

## Verified offline coverage

- Synthetic RGB variance, exactly 5000 nonzero depth, q at upper+.01 rad, finite grip and increasing counters accepted.
- Reject constant right camera, 4999 depth, NaN encoder, q=1.011 with upper 1, each stale seq/stamp/published, and equal lower/upper limits.

## Untested scope

- Actual camera/depth content/calibration, frame synchrony or wall-clock freshness, grip bounds/force, real/sim acquisition and coordinated motion.

## Strengths

- Offline fail-closed gates for declared evidence shape/order and calibration boundary. Extracted no host dependency.

## Limitations

- Does not check exact image resolution, depth magnitude, grip aperture bounds, cross-frame synchronization or absolute time. Synthetic pass is not operational permission.

## Offline run

From the repository root, use Python 3.12 with requirements-dev.txt and requirements-compute.txt installed. The example constructs synthetic data and explicitly checks the results.

```sh
python -B skills/shared/tower-evidence-packet-check/0.1.0/example.py
python -B -O skills/shared/tower-evidence-packet-check/0.1.0/example.py
```

This extracted pure function does not import the other archived host-dependent code. Structural validation checks the public source digest.
