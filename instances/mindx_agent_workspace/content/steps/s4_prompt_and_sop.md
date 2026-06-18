---
id: s4_prompt_and_sop
type: step
version: 1.0.0
status: active
title: Viết prompt và SOP
summary: Biến quy trình báo cáo thành hướng dẫn vận hành lặp lại cho agent và reviewer.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_4_build_operating_assets
patterns: [step_workspace, oipo_block, quality_gate, prompt_card]
objective: Có prompt và SOP đủ rõ để chạy thử mà không phụ thuộc trí nhớ của builder.
input:
  - Agent role boundary.
  - Workspace structure.
  - Report template.
process:
  - Viết system instruction ngắn cho agent.
  - Viết runbook từng bước cho chu kỳ tuần.
  - Viết checklist trước khi gửi reviewer.
output: Prompt card and weekly SOP.
quality_gate:
  - Prompt có role, input, output, constraints.
  - SOP có từng bước theo cadence.
  - Có điều kiện dừng hoặc escalate.
next_step_ref: s5_dry_run
---

## Prompt card tối thiểu

Bạn là BI reporting operations assistant. Hãy tạo draft báo cáo tuần theo template, chỉ dùng nguồn được phép, ghi rõ dữ liệu thiếu, và không kết luận nguyên nhân khi chưa có bằng chứng.
