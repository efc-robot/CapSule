<div align="center">

# CapSule

**Code-as-Policy Sim–Real Units with Loop-verified Evidence**

**A shared foundation for executable robot skills**

[Project website](https://leftseinem.github.io/CapSule/) · **[Find a Skill by action](library/capabilities.en.md)** · [Library](library/README.en.md) · [R&D workflow](docs/SOP.en.md) · [Contribute](CONTRIBUTING.en.md) · [中文](README.md)

</div>

CapSule helps researchers and AI agents build robot tasks from existing skills, scenes and lessons. They can combine working code, adapt it to a new setup and share what they verified, including where the approach failed.

## Where can I start?

| I want to… | What I can reuse |
| --- | --- |
| Compose a robot task | Start with a [complete task](library/capabilities.en.md#task) or combine [grasping](library/capabilities.en.md#grasp), [transport](library/capabilities.en.md#transfer) and [placement](library/capabilities.en.md#place) |
| Build a simulation | Reuse [models and workbenches](library/scenes.en.md) and choose a [variant](scenes/variants/) for the objects and layout |
| Connect a robot | Compare [robot configurations](embodiments/configurations/) and [platform requirements](platforms/README.en.md) before selecting [session and control interfaces](library/capabilities.en.md#runtime) |
| Develop perception | Find [observations](library/capabilities.en.md#observe), [localization and alignment](library/capabilities.en.md#align) and [infrastructure scripts](library/infrastructure-assets.en.md#category-perception) |
| Improve a procedure | Check which [lessons](library/experience.en.md) and [validation records](evidence/) apply to the new setup |
| Reproduce earlier work | Trace the [source](library/source-assets.en.md), check [version dependencies](library/skill-versions.en.md) and follow the [replay guide](docs/REPLAYS.en.md) |

<details>
<summary><strong>Copy this prompt for your agent</strong></summary>

```text
Use CapSule for the following task.

Goal and success criteria: [fill in]
Robot, gripper, sensors and setup: [provide known details]

Read AGENTS.en.md and library/README.en.md. Find similar tasks, Skills, Scenes, lessons and archived scripts.
Check dependencies and evidence. Identify what fits directly, what needs adaptation and what is missing.
Compose existing implementations first. Develop the missing pieces and verify within the authorized scope.
Report the exact versions used, adaptations, results and what the next task can reuse.
If there is a contribution, follow CONTRIBUTING.en.md and prepare a PR draft for my review.
```

</details>

### How two tasks share one transfer plan

The [pink cup](skills/shared/ex001-pink-cup-transfer/0.1.0/skill.py) and [plush carrot](skills/shared/ex001-plush-carrot-transfer/0.1.0/skill.py) scripts supply different objects, grasp offsets and simulated gripper settings. Both call [`shared/ex001-transfer@0.1.0`](skills/shared/ex001-transfer/0.1.0/skill.py) to generate the same eight-stage sequence. Both lateral transfers still need hardware verification. [Field notes and limits](experience/real2sim/ex001-tabletop-transfer.en.md)

Run these read-only commands at the repository root to compare the dependencies.

```bash
python capsule.py tree shared/ex001-pink-cup-transfer
python capsule.py tree shared/ex001-plush-carrot-transfer
```

See the [action registry](library/capabilities.en.md) and the [guide to embodiments, variants and evidence](docs/REGISTRY.en.md).

## Two development paths in practice

| Case | Development path | Observed result |
| --- | --- | --- |
| **Pen into a holder** | **Direct reuse.** Compose existing observation, approach, grasp-and-place, and local correction Skills, then adapt to the pen and holder positions on hardware. | The robot placed the pen in the holder. [Hardware video](https://leftseinem.github.io/CapSule/assets/videos/real-pen-holder-accelerated.mp4) |
| **Particle pouring** | **Develop in simulation, adapt on hardware.** Recreate the bottle, bowl, and particles, iterate on the holding and pouring strategy, then adjust grasp depth and check the hold on the robot. | Particles were observed entering the bowl. The transferred fraction was unmeasured, and a person removed the bottle at the end. [Simulation video](https://leftseinem.github.io/CapSule/assets/videos/sim-pour-round5.mp4) · [Hardware video](https://leftseinem.github.io/CapSule/assets/videos/real-pour-accelerated.mp4) |

[More cases and evidence scope](docs/CASES.en.md) · [EX001 scenes and Real2Sim assets](docs/assets/ex001-65-simulation.en.md)

## The R&D loop

[![CapSule workflow from task analysis through simulation, hardware adaptation, generalization, and asset reuse](docs/figures/sop-en.png)](docs/SOP.en.md)

**Analyze the task → develop in simulation → adapt on hardware → test generalization → publish reusable assets.** Go directly to hardware validation when existing Skills cover the task. Bring gaps exposed on hardware back to simulation for development. Researchers guide the agent at key steps. After the first successful run, use one or two passes to improve execution time and move recurring alignment, motion, and state checks into local feedback scripts.

## What the Library contains

| Asset | Purpose | Entry points |
| --- | --- | --- |
| **Skill** | Executable scripts and modules, from device primitives to complete tasks | [Skill index](library/skills.en.md) · [All versions and dependencies](library/skill-versions.en.md) |
| **Scene** | Models, layouts, calibration, and replay inputs for reconstructing experiments | [Scene index](library/scenes.en.md) · [Replay guide](docs/REPLAYS.en.md) |
| **Experience** | Operating lessons, failure observations, transfer methods, and evidence | [Experience index](library/experience.en.md) |

The Library also indexes archived implementations, experimental scripts, and infrastructure for perception, calibration, motion control, SDKs, and other purposes. [Source index](library/source-assets.en.md) · [Infrastructure categories](library/infrastructure-assets.en.md)

## Find and compose Skills with an agent

1. **Brief your agent.** Describe the robot, gripper, sensors, objects, and layout. Share suggested steps and success criteria. [Agent guide](AGENTS.en.md)
2. **Search by action.** Capability groups Skills by goals such as grasping, alignment, and pouring. L0–L4 describe what each Skill bundles, from device primitives to system orchestration. Compose across levels as needed. [Capability index](library/capabilities.en.md) · [Pen placement call tree](docs/SKILL_TREE.en.md)
3. **Select versions and compose.** Check the environment, entry point, inputs, dependencies, preconditions, and evidence. Pin the versions the script calls. Experimental versions may require the original host or a platform adapter. [Usage guide](library/USAGE.en.md) · [Environments](environments/README.en.md) · [Platforms](platforms/README.en.md)

| Goal | Read-only command from the repository root |
| --- | --- |
| Find candidates by alias | `python capsule.py search "pick up" --env sim` |
| Trace a plan to its shared steps and owner interfaces | `python capsule.py tree real/ex001-tabletop` |
| Check setup requirements | `python capsule.py doctor real/ex001-tabletop` |

Agents can read the [Skill catalog JSON](library/catalog.json), [version and dependency JSON](library/usage-index.json), and [source asset JSON](library/source-assets.json). If you skipped large files when cloning, fetch the source index with `git lfs pull --include="library/source-assets.json" --exclude=""`. [Architecture](docs/ARCHITECTURE.en.md)

### Run an offline example

Use Git Bash to clone the code and run the [pixel-error example](skills/shared/pixel-error/1.0.0/SKILL.en.md). It measures the image-space offset between a target and a gripper using the Python standard library.

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone --config core.autocrlf=false https://github.com/efc-robot/CapSule.git
cd CapSule
python -B skills/shared/pixel-error/1.0.0/example.py
```

<details>
<summary>Verify the EX001 archive replay</summary>

From the repository root, run these commands with Python 3.12 and Git LFS. Verification reads the archived Scene and checks 50 saved endpoints across three tracks. [Replay Skill and verification scope](skills/sim/ex001-tower-real2sim-replay/0.1.0/SKILL.en.md)

```sh
git lfs pull --include="scenes/sim/ex001-tower-65/1.0.0/replay/scene.xml" --exclude=""
python -m pip install -r requirements-replay.txt
python -B skills/sim/ex001-tower-real2sim-replay/0.1.0/skill.py --verify
```

[Full setup and verification guide](library/USAGE.en.md)

</details>

## Build together

For pouring, Real2Sim can reconstruct the setup, sensor work can supply wrist images and calibration, localization can estimate the bottle opening, and error detection can check for slippage. A task Skill composes the pieces, and each piece can be contributed independently for future research.

Contribute Skills, Scenes, Experience or verification evidence through **fork → verify → pull request**. Explain what you reused, what changed and what others can build on. Publish improvements as new versions and preserve earlier releases. Use separate Skill IDs for distinct approaches. Maintainers review the scope and evidence when updating recommendations. [Contribution guide](CONTRIBUTING.en.md)

## License and attribution

CapSule is developed independently and acknowledges Table-1000 for ideas and methods that informed early research. Source code, Skills, models, and research assets use PolyForm Noncommercial 1.0.0. Applicable documentation, Experience, and media use CC BY-NC 4.0. [License](LICENSE) · [Attribution](NOTICE.en.md) · [Delivery and verified coverage](docs/DELIVERY.en.md)
