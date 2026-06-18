---
id: s3_workspace_structure
type: step
version: 1.0.0
status: active
title: Thiết kế cấu trúc workspace
summary: Chọn các thư mục, tài liệu và template mà agent sẽ dùng trong tool riêng.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_3_design_agent_workspace
patterns: [step_workspace, oipo_block, quality_gate, checklist]
objective: Có workspace map đủ rõ để builder triển khai trong Google Antigravity hoặc công cụ tương tự.
input:
  - Source inventory.
  - Report template mục tiêu.
  - SOP nháp.
process:
  - Tạo nhóm context cố định.
  - Tạo nhóm input theo tuần.
  - Tạo nhóm output/report.
  - Tạo nhóm review và issue log.
output: Agent workspace structure map.
quality_gate:
  - Context cố định tách khỏi dữ liệu theo tuần.
  - Output nháp tách khỏi output đã duyệt.
  - Có nơi ghi issue và correction.
next_step_ref: s3_human_review_model
---

## Gợi ý cấu trúc

- `01_context`
- `02_weekly_inputs`
- `03_draft_reports`
- `04_review_notes`
- `05_approved_outputs`
