---
id: s2_quality_risks
type: step
version: 1.0.0
status: active
title: Xác định rủi ro chất lượng
summary: Nhận diện lỗi dữ liệu, lỗi diễn giải và rủi ro bảo mật trước khi thiết kế agent.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_2_map_bi_context
patterns: [step_workspace, oipo_block, quality_gate, checklist]
objective: Có risk list giúp agent workspace biết khi nào cần dừng hoặc escalate.
input:
  - Lỗi báo cáo từng xảy ra.
  - Quy định bảo mật dữ liệu.
  - Các chỉ số dễ bị hiểu sai.
process:
  - Ghi lỗi dữ liệu thường gặp.
  - Ghi lỗi nhận định thường gặp.
  - Ghi trường hợp agent phải hỏi lại hoặc chuyển người review.
output: BI reporting risk checklist.
quality_gate:
  - Có rule xử lý dữ liệu thiếu hoặc bất thường.
  - Có rule không suy diễn khi thiếu bằng chứng.
  - Có escalation path cho dữ liệu nhạy cảm.
next_step_ref: s3_agent_role_boundary
---

## Ví dụ rủi ro

Agent thấy doanh thu giảm nhưng không được kết luận nguyên nhân nếu chưa có dữ liệu về nguồn lead, conversion hoặc campaign.
