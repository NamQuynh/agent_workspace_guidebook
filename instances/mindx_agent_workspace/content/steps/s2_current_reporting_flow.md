---
id: s2_current_reporting_flow
type: step
version: 1.0.0
status: active
title: Map luồng báo cáo hiện tại
summary: Hiểu cách báo cáo đang được tạo trước khi giao việc cho agent.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_2_map_bi_context
patterns: [step_workspace, oipo_block, quality_gate]
objective: Có AS-IS reporting flow để biết agent nên hỗ trợ đoạn nào.
input:
  - Các bước tạo báo cáo hiện tại.
  - Người phụ trách từng bước.
  - Lỗi hoặc bottleneck thường gặp.
process:
  - Liệt kê từng bước từ lấy dữ liệu đến gửi báo cáo.
  - Đánh dấu bước thủ công, lặp lại, dễ lỗi.
  - Chọn điểm agent hỗ trợ trước.
output: AS-IS reporting flow.
quality_gate:
  - Có ít nhất một bottleneck rõ.
  - Không cố tự động hóa toàn bộ luồng ngay.
  - Có điểm handoff giữa agent và người review.
next_step_ref: s2_quality_risks
---

## Nguyên tắc

Agent nên hỗ trợ phần lặp lại và chuẩn hóa trước. Quyết định cuối vẫn do người phụ trách.
