---
id: s1_reporting_cadence
type: step
version: 1.0.0
status: active
title: Chốt cadence báo cáo
summary: Xác định nhịp tuần, deadline, người nhận và phạm vi báo cáo.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_1_define_operating_mission
patterns: [step_workspace, oipo_block, quality_gate, checklist]
objective: Có operating rhythm để agent biết khi nào cần chuẩn bị, kiểm tra và handoff.
input:
  - Lịch họp hoặc lịch review nội bộ.
  - Deadline hiện tại của báo cáo.
  - Danh sách người nhận.
process:
  - Chọn ngày giờ chốt dữ liệu.
  - Chọn ngày giờ gửi báo cáo nháp cho reviewer.
  - Chọn ngày giờ phát hành bản cuối.
  - Ghi rõ việc agent không tự gửi báo cáo khi chưa được duyệt.
output: Cadence map cho báo cáo BI hàng tuần.
quality_gate:
  - "Có ít nhất ba mốc thời gian: data cut-off, review, publish."
  - Có reviewer trước khi phát hành.
  - Có phạm vi không xử lý trong MVP.
next_step_ref: s1_decision_users
---

## Gợi ý cadence

- Thứ Sáu 17:00: chốt dữ liệu tuần.
- Thứ Hai 09:00: agent chuẩn bị draft.
- Thứ Hai 10:30: reviewer kiểm tra.
- Thứ Hai 14:00: phát hành nội bộ.
