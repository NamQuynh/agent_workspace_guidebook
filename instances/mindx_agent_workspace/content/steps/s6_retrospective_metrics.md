---
id: s6_retrospective_metrics
type: step
version: 1.0.0
status: active
title: Đo retrospective metrics
summary: Đo giá trị vận hành và lỗi để biết workspace có thật sự giúp ích không.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_6_operate_and_improve
patterns: [step_workspace, oipo_block, quality_gate]
objective: Có chỉ số đơn giản để quyết định tiếp tục, sửa hoặc dừng workspace.
input:
  - Issue log.
  - Review notes.
  - Time spent before/after.
process:
  - Chọn một metric tiết kiệm thời gian.
  - Chọn một metric chất lượng.
  - Chọn một metric an toàn.
  - Review sau 2-4 chu kỳ.
output: Retrospective metric set.
quality_gate:
  - Metric đo được bằng cách đơn giản.
  - Có baseline hoặc ước lượng trước khi dùng agent.
  - Có điều kiện dừng nếu lỗi tăng.
next_step_ref: s6_scale_governance
---

## Metric gợi ý

- Thời gian tạo draft.
- Số correction trên mỗi báo cáo.
- Số lần escalate do dữ liệu thiếu hoặc nhạy cảm.
