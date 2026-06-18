---
id: s6_scale_governance
type: step
version: 1.0.0
status: active
title: Quyết định mở rộng hoặc dừng
summary: Chọn tiếp tục, cải tiến, mở rộng sang báo cáo khác hoặc dừng workspace.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_6_operate_and_improve
patterns: [step_workspace, oipo_block, quality_gate]
objective: Có governance nhẹ để workspace không mở rộng khi chưa đủ bằng chứng.
input:
  - Retrospective metrics.
  - Issue log.
  - Reviewer feedback.
process:
  - Tổng hợp kết quả sau vài chu kỳ.
  - So sánh lợi ích với rủi ro và effort.
  - Chọn operate, improve, scale hoặc retire.
output: Scale or improve decision.
quality_gate:
  - Quyết định dựa trên bằng chứng vận hành.
  - Có owner cho bước tiếp theo.
  - Không scale nếu QA hoặc escalation chưa ổn.
next_step_ref: null
---

## Kết luận guidebook

Một Agent Workspace đáng tin không chỉ có prompt hay. Nó cần context sạch, SOP rõ, reviewer thật, và vòng cải tiến sau mỗi chu kỳ vận hành.
