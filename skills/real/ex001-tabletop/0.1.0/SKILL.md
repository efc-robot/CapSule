# EX001 桌面策略单阶段审核执行

[English](SKILL.en.md)

单右臂实验版本。真机未验证。详细条件、依赖和验证范围见 [清单](skill.yaml)。

任务名为 orange-bottle-push、pink-cup-transfer、plush-carrot-transfer。使用 ex00165-sdk-session 已绑定的 SolClient，调用 `call(task, owner, planner, review=review)` 默认只观测和预览。入口不启动服务，不切模式，不复位。

现场规划器的 next_stage(plan, observation, positions) 必须依据已验证的进度、现场标定、实时杯位或物体位姿及运动检查，返回阶段名和符合原 motion-guard 的命令。阶段名为 approach 或计划里的动作名。positions 是 17 轴实测值。禁止直接使用仿真指角、旧路径和旧审核记录。review 必须提供原审核器要求的独立证据。

仅在现场批准的监督会话中显式提交一个阶段。reserve(stage, id) 必须先持久化回执编号、拒绝重复阶段并返回 True。中断或 pending 时只调用 `lookup(owner, id)` 查询。verified 仅表示命令已核验，须单独观测物体、确认任务进度再规划下一步。异常向上抛出。

```bash
python -B -m unittest discover -s tests -p test_ex001_tabletop.py
```

现场规划器必须实现 check_observation(observation, stage)，在提交前核验观测时效与可靠性。缺失检查或未明确返回 True 时停止。入口在规划前剔除模拟夹爪角度。
