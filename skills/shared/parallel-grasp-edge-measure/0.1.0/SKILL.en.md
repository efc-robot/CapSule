# parallel-grasp-edge-measure 0.1.0

[中文](SKILL.md)

Estimate opposed, approximately parallel edges in a caller-rectified top image centered on the grasp tool.

Entry · `skill.py:call(image_bgr, mm_per_pixel, jaw_span_mm)`

Status · `partial`, `offline-verified`
[Manifest](skill.yaml) · [Entry source](skill.py) · [Archived function](../../../../archive/source/65-real/parallel_grasp.py) (`measure_edges`) · [Evidence](evidence/validation.json)

## Inputs and units

- image_bgr: OpenCV-compatible three-channel BGR top view (example uint8 H×W×3), image center equals projected tool center. Image +x follows jaw axis, +y follows image rows.
- mm_per_pixel: positive finite metric scale in mm/px; jaw_span_mm: positive finite jaw span in mm.

## Preconditions

- Metric rectification and center alignment must already be correct. Candidate segments are near image vertical, projected segment length ≥20% jaw span. Opposing edges straddle origin, width ≤ jaw span, orientation difference ≤6°, shared overlap ≥max(half width,20% jaw span), overlap close to center.

## Return and postconditions

- Returns frozen ParallelEdges dataclass or None. Fields across_mm (normal midpoint offset), yaw_deg (negative mean atan(dx/dy)), width_mm (normal separation), shared_mm (overlap along edge), midpoint_mm (x,y relative tool center), normal (unit 2-vector in rectified image plane).

## Failure feedback

- ValueError for nonpositive or nonfinite scale/span. None for no qualifying or ambiguous candidate; malformed image may raise OpenCV errors.

## Verified offline coverage

- Synthetic 200×240 BGR centered rectangle 80×140 px at .5 mm/px, jaw span 60 mm: width≈40 mm, overlap≈70 mm, near-zero midpoint/yaw; blank and 30 mm span return None; zero scale rejected.

## Untested scope

- Real object images, occlusion, reflections, clutter, rotated/ambiguous edge combinations beyond the fixture, metric calibration, closed-loop grasp, true/sim load success.

## Strengths

- Uses luminance and chroma line segments, no assumed object width, rejects ambiguous high-scoring alternatives.

## Limitations

- Local visible-section geometry only, no depth estimation or world-frame conversion, no actuation. Image and scale quality are caller responsibility.

## Offline run

From the repository root, use Python 3.12 with requirements-dev.txt and requirements-compute.txt installed. The example constructs synthetic data and explicitly checks the results.

```sh
python -B skills/shared/parallel-grasp-edge-measure/0.1.0/example.py
python -B -O skills/shared/parallel-grasp-edge-measure/0.1.0/example.py
```

The entry checks the public archive SHA-256 through capsule_loader, with scoped module aliases and import paths restored after invocation.
