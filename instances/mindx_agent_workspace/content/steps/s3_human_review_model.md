---
id: s3_human_review_model
type: step
version: 1.0.0
status: active
title: Thiết kế human review
summary: Xác định ai duyệt, duyệt gì, và khi nào agent phải dừng.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_3_design_agent_workspace
patterns: [step_workspace, oipo_block, quality_gate]
objective: Có review model để bảo đảm báo cáo BI không được phát hành chỉ bằng output agent.
input:
  - Risk checklist.
  - Report cadence.
  - Decision-user brief.
process:
  - Chọn reviewer chính.
  - Chọn checklist duyệt.
  - Xác định điều kiện reject hoặc sửa.
output: Human review model.
quality_gate:
  - Có reviewer chính và backup.
  - Có checklist duyệt trước publish.
  - Có rule xử lý insight không chắc chắn.
next_step_ref: s4_source_pack
---

## Câu hỏi review cốt lõi

Insight có dựa trên dữ liệu được phép dùng không, có diễn giải quá mức không, và có hành động tuần tới rõ không?
