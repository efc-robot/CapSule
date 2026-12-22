# CapSule R&D SOP

Chinese: [SOP.md](SOP.md).

Task analysis → Simulation development → Hardware fitting → Generalization verification → Capability accumulation → next task.

See the [SOP diagram](figures/sop-en.png).

## 01 Task analysis

Define goals, scene, objects, success criteria and observations. Search the Library for Skill, Scene and Experience, draw the call tree and identify reuse, adaptation and missing nodes.

## 02 Simulation development

Select or build a simulation Scene, compose executable task scripts and record versions, dependencies, and results. Use controlled perturbations or demonstrations when needed. Record sources and license. Simulation evidence applies to simulation.

## 03 Hardware fitting

Select the real Scene and check observation and equipment interfaces. Retain task structure where valid and split stages where live observations alter decisions. Independently validate calibration, local control and result checks. Execute through the approved device entrypoint and read back actual state after key actions. Record configuration, observations, actions and evidence.

## 04 Generalization verification

Within declared scope vary objects, layouts, tasks or initial conditions. Run the frozen recommendation first and record successes, failures, interventions and divergence. Address missing capabilities through new versions or routes and link the experience.

## 05 Capability accumulation

Maintainers review versions, coverage, limitations and evidence before updating recommendations. Preserve intermediate Skills and evidence.

## Feedback paths

Simulation failures return to simulation development. Hardware deviations return to hardware fitting. Generalization failures return to development of the missing capability.

Choose finer boundaries when new observations alter subsequent actions and retain coarser boundaries for stable continuous operations. Statuses are experimental (under exploration), partial (some stages verified), verified (declared coverage passes criteria), and deprecated (replacement exists, prior version retained).
