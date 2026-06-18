---
id: s5_escalation_path
type: step
version: 1.0.0
status: active
title: Thiết kế escalation path
summary: Chốt khi nào agent phải dừng, hỏi lại hoặc chuyển cho người phụ trách.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_5_validate_weekly_run
patterns: [step_workspace, oipo_block, quality_gate, checklist]
objective: Có đường xử lý ngoại lệ cho dữ liệu thiếu, nhạy cảm, hoặc kết luận không chắc chắn.
input:
  - Quality risks.
  - QA result.
  - Human review model.
process:
  - Chọn loại issue phải escalate.
  - Gán owner xử lý.
  - Ghi cách phản hồi trong report khi chưa xử lý xong.
output: Escalation path.
quality_gate:
  - Có điều kiện dừng rõ.
  - Có owner cho từng loại issue.
  - Có câu chữ an toàn khi thiếu bằng chứng.
next_step_ref: s6_weekly_cycle
---

## Ví dụ điều kiện dừng

Agent phát hiện dữ liệu doanh thu tuần bị thiếu một nguồn chính, nên không được kết luận tăng/giảm cho toàn bộ funnel.
