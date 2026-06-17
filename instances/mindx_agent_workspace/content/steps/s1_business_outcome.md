---
id: s1_business_outcome
type: step
version: 1.0.0
status: active
title: Chốt business outcome
summary: Xác định báo cáo BI hàng tuần giúp ra quyết định gì.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_1_define_operating_mission
patterns: [step_workspace, oipo_block, quality_gate, good_weak_compare]
objective: Có một outcome vận hành cụ thể, không chỉ là mong muốn tạo báo cáo đẹp hơn.
input:
  - Mục tiêu kinh doanh hoặc vận hành đang cần theo dõi.
  - Người ra quyết định chính.
  - Báo cáo hoặc dashboard hiện có nếu có.
process:
  - Viết một câu mô tả quyết định mà báo cáo phải hỗ trợ.
  - Tách kết quả kinh doanh khỏi output báo cáo.
  - Chọn một outcome ưu tiên cho MVP.
output: Business outcome statement cho chu kỳ báo cáo tuần.
quality_gate:
  - Outcome gắn với quyết định hoặc hành động cụ thể.
  - Không dùng mục tiêu mơ hồ như "theo dõi tốt hơn".
  - Có owner xác nhận outcome.
next_step_ref: s1_reporting_cadence
---

## Ví dụ BI

"Mỗi thứ Hai, trưởng bộ phận xem nhanh doanh thu, pipeline và cảnh báo lệch kế hoạch để quyết định ưu tiên follow-up trong tuần."

## Good vs Weak

Good: "Giúp trưởng bộ phận quyết định 3 nhóm khách hàng cần follow-up trong tuần."

Weak: "Tạo báo cáo tự động cho đẹp và nhanh."
