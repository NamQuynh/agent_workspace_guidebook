---
id: s6_weekly_cycle
type: step
version: 1.0.0
status: active
title: Đưa vào chu kỳ tuần
summary: Biến SOP thành lịch vận hành lặp lại với owner, deadline và review.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_6_operate_and_improve
patterns: [step_workspace, oipo_block, quality_gate, checklist]
objective: Có weekly operating cycle để workspace không chỉ là prototype.
input:
  - Cadence map.
  - SOP.
  - QA checklist.
process:
  - Gán owner cho từng mốc.
  - Chọn lịch nhắc việc.
  - Chọn nơi lưu output đã duyệt.
  - Chọn cách ghi issue log.
output: Weekly operating cycle.
quality_gate:
  - Có owner, reviewer và backup.
  - Có thời điểm khóa input và phát hành output.
  - Có nơi lưu approved report và issue log.
next_step_ref: s6_retrospective_metrics
---

## Nguyên tắc

Một workspace tốt phải dễ chạy lại vào tuần sau mà không cần giải thích lại từ đầu.
