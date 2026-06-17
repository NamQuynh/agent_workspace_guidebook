---
id: s2_source_inventory
type: step
version: 1.0.0
status: active
title: Lập danh mục nguồn dữ liệu
summary: Ghi các nguồn dữ liệu hoặc artifact mà người vận hành sẽ dùng ngoài guidebook.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_2_map_bi_context
patterns: [step_workspace, oipo_block, quality_gate, checklist]
objective: Có inventory đủ để builder biết agent sẽ đọc hoặc tham chiếu nguồn nào trong workspace riêng.
input:
  - Dashboard hiện có.
  - File báo cáo tuần cũ.
  - Nguồn CRM, sales, marketing hoặc operations được phép dùng.
process:
  - Ghi tên nguồn và owner.
  - Ghi tần suất cập nhật.
  - Ghi dữ liệu nhạy cảm hoặc không được đưa vào agent.
output: Source inventory cho BI weekly report.
quality_gate:
  - Mỗi nguồn có owner.
  - Biết nguồn nào dùng trực tiếp, nguồn nào chỉ dùng để đối chiếu.
  - Có rule không đưa dữ liệu nhạy cảm vào public guidebook.
next_step_ref: s2_current_reporting_flow
---

## Lưu ý an toàn

Guidebook chỉ mô tả cấu trúc inventory. Không đưa file dữ liệu thật vào repo hoặc Streamlit app public.
