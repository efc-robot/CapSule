# EX001 reviewed tabletop stage

[中文](SKILL.md)

Experimental right-arm version. Hardware unverified. See the [manifest](skill.yaml) for requirements and evidence.

Tasks are orange-bottle-push, pink-cup-transfer and plush-carrot-transfer. Use a SolClient bound through ex00165-sdk-session. `call(task, owner, planner, review=review)` observes and previews by default. No server startup, mode switch or reset.

The site planner implements next_stage(plan, observation, positions) returning an approach or plan stage and a guard-compatible command using verified progress, calibration, scene and 17 measured axes. Do not reuse simulated jaw angles, old paths or prior reviews. Supply independent evidence via review.

Explicit submission requires onsite supervision. reserve(stage, id) persists the receipt ID, prevents duplicate stages and returns True. On interruption or pending, only query `lookup(owner, id)`. Verify the physical task separately after a verified command. Exceptions propagate.

```bash
python -B -m unittest discover -s tests -p test_ex001_tabletop.py
```

The planner must implement check_observation(observation, stage). It must confirm fresh, reliable observations before submission. Missing checks or a result other than True halt the stage. The hardware path removes simulation finger values before planning.
