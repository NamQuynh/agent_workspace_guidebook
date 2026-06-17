---
id: s5_dry_run
type: step
version: 1.0.0
status: active
title: Chạy dry run
summary: Thử toàn bộ chu kỳ báo cáo bằng dữ liệu mô phỏng hoặc dữ liệu được phép.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_5_validate_weekly_run
patterns: [step_workspace, oipo_block, quality_gate, checklist]
objective: Có bằng chứng workspace chạy được từ input đến draft report mà không bỏ qua review.
input:
  - Source pack.
  - Prompt and SOP.
  - Report template.
process:
  - Chuẩn bị input thử.
  - Chạy agent tạo draft.
  - Ghi lỗi và điểm không chắc chắn.
  - Đưa reviewer kiểm tra.
output: Dry-run log.
quality_gate:
  - Có draft report.
  - Có danh sách lỗi hoặc correction.
  - Có review note của người phụ trách.
next_step_ref: s5_quality_check
---

## Quy tắc

Dry run không chứng minh production-ready. Nó chỉ chứng minh workspace đủ điều kiện để sửa và kiểm chứng tiếp.
