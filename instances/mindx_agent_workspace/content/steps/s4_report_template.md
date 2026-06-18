---
id: s4_report_template
type: step
version: 1.0.0
status: active
title: Tạo report template
summary: Chuẩn hóa cấu trúc báo cáo để agent draft đều tay qua từng tuần.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_4_build_operating_assets
patterns: [step_workspace, oipo_block, quality_gate, good_weak_compare]
objective: Có mẫu báo cáo giúp người nhận đọc nhanh lệch kế hoạch, nguyên nhân có bằng chứng, và action tiếp theo.
input:
  - Decision-user brief.
  - KPI definitions.
  - Existing report samples if allowed.
process:
  - Chọn các section cố định.
  - Ghi tiêu chuẩn cho mỗi section.
  - Ghi rule khi không đủ dữ liệu.
output: Weekly BI report template.
quality_gate:
  - Có executive summary ngắn.
  - Có bảng chỉ số chính.
  - Có phần insight kèm evidence.
  - Có action tuần tới.
next_step_ref: s4_prompt_and_sop
---

## Skeleton báo cáo

1. Tóm tắt tuần.
2. Chỉ số lệch kế hoạch.
3. Insight có bằng chứng.
4. Rủi ro hoặc dữ liệu thiếu.
5. Hành động đề xuất.
