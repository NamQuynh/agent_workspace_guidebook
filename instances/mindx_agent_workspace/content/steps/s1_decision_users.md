---
id: s1_decision_users
type: step
version: 1.0.0
status: active
title: Xác định người dùng quyết định
summary: Làm rõ ai đọc báo cáo, họ cần thấy gì, và điều gì không nên đưa vào.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_1_define_operating_mission
patterns: [step_workspace, oipo_block, quality_gate]
objective: Có audience profile đủ rõ để thiết kế output báo cáo phù hợp.
input:
  - Danh sách người nhận báo cáo.
  - Vai trò ra quyết định.
  - Mẫu câu hỏi thường gặp sau mỗi kỳ báo cáo.
process:
  - Phân loại primary reader và secondary reader.
  - Viết 3 câu hỏi họ cần báo cáo trả lời.
  - Loại bỏ phần chỉ "nice to have".
output: Decision-user brief.
quality_gate:
  - Có một primary reader rõ.
  - Có 3 câu hỏi quyết định.
  - Có danh sách thông tin không cần trong MVP.
next_step_ref: s2_source_inventory
---

## Ví dụ câu hỏi quyết định

- Tuần này chỉ số nào lệch kế hoạch?
- Lệch do nguồn nào hoặc nhóm nào?
- Cần hành động gì trong 5 ngày tới?
