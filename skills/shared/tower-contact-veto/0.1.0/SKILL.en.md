# tower-contact-veto 0.1.0

[中文](SKILL.md)

Aggregate per-side contact evidence with adjust flags while preserving unknown evidence. This is the extracted pure contact_veto function.

Entry · `skill.py:call(measurements)`

Status · `partial`, `offline-verified`
[Manifest](skill.yaml) · [Entry source](skill.py) · [Archived function](../../../../archive/source/65-real/align_contact.py) (`contact_veto`) · [Evidence](evidence/validation.json)

## Inputs and units

- measurements: mapping side keys to records. Each may contain contact mapping with status (e.g. adjust, no_veto, unknown) and optional original fields/reasons. Side keys normally left/right.

## Preconditions

- Present contact mappings must contain status. Caller provides measured evidence; this entry does not compute image geometry or require both sides.

## Return and postconditions

- Returns dict adjust (list of keys with contact.status==adjust, in iteration order) and arms (per-side contact record as supplied, or {status: unknown} when contact absent). Units/frames of optional fields stay as supplied.

## Failure feedback

- Missing status in a present contact raises KeyError; malformed inputs can raise TypeError/AttributeError. Unknown is retained, not interpreted as proven contact.

## Verified offline coverage

- Left adjust/short_capture and absent right produce adjust=[left] and right=unknown; no_veto plus unknown yields empty adjust without deleting unknown; missing status rejected.

## Untested scope

- Upstream capture_screen image edge geometry, depth/coverage estimates, physical contact, load sharing and real/sim grasp or closure authorization.

## Strengths

- Preserves both supplied flags and details without robot dependencies.

## Limitations

- An empty adjust list is not evidence of successful closure. No side count, value vocabulary, physical unit or coordinate validation. Local extracted implementation avoids importing archived robot modules.

## Offline run

From the repository root, use Python 3.12 with requirements-dev.txt and requirements-compute.txt installed. The example constructs synthetic data and explicitly checks the results.

```sh
python -B skills/shared/tower-contact-veto/0.1.0/example.py
python -B -O skills/shared/tower-contact-veto/0.1.0/example.py
```

This extracted pure function does not import the other archived host-dependent code. Structural validation checks the public source digest.
