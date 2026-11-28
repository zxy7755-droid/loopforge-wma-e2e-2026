# LoopForge × WMA 全链路研发 SOP 演示仓库

本仓库用于演示「需求进入 LoopForge → 需求澄清 → PRD → WorkBuddy Managed Agents 开发
→ 独立测试 → 代码推送 GitHub → 交付签收」的完整闭环。

- 编排：LoopForge 0.4.2 + WMA 影子执行器（`loopforge-wma`），部署在 CVM 43.137.2.83
- 开发节点：WorkBuddy Managed Agents 云沙箱，经 COS 预签名 URL 交接代码与产物
- 交付：LoopForge 原生交付节点把 `repo/` 的代码改动提交并推送到本仓库的功能分支
- 初始版本故意埋了一个缺陷：`calc.add(2, 3)` 返回 `-1`，由 SOP 修复

本地验证：`python3 test_calc.py`，通过时输出 `all tests passed`。
