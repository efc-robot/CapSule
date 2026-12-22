# isaac-episode-state-replay 0.1.0

[English](SKILL.en.md)

恢复归档单环境状态

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/sim/isaaclab/replay.py) (`set_state`) · [证据](evidence/validation.json)

## 输入与单位

- env：RobotEnv 样式，含 device、env.scene.reset_to、place_kinematic、env.sim.forward；state 为嵌套字典，叶子支持 .to(device)（原 torch tensor，env 轴保留），记录姿态/关节单位继承源状态。

## 进入条件

- 原宿主提供兼容场景、相对状态树、omni.physx 接口；入口不读取 HDF5、不核验状态维度或资产一致性。

## 返回与退出条件

- 递归迁移 tensor 到 env.device；依次 scene.reset_to(state,is_relative=True)、env.place_kinematic(state)、sim.forward()、get_physx_interface().update_transformations(False,True)。返回 None，不重新运行历史动作或物理轨迹。

## 失败反馈

- 叶子迁移失败时尚无场景写入；后续宿主异常直接传播，可能部分恢复。

## 本次离线覆盖

- Mock tensor/scene/PhysX 得 reset→place→forward→update，relative=true、flags false/true；迁移拒绝时无新增回调。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实 torch/HDF5 状态、渲染、刚体和速度恢复。

## 优点

- 保持真实源码调用次序与相对状态语义。

## 局限性

- 仅验证本次合成宿主回调、输入检查及返回契约。
- 原模块顶层导入 h5py/torch，本次只提供 import stub 与 .to 回调。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/isaac-episode-state-replay/0.1.0/example.py
python -B -O skills/sim/isaac-episode-state-replay/0.1.0/example.py
```
