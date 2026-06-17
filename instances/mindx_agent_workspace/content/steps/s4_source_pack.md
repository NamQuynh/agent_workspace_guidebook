---
id: s4_source_pack
type: step
version: 1.0.0
status: active
title: Tạo source pack
summary: Chuẩn hóa mô tả nguồn, định nghĩa chỉ số, giới hạn và quy tắc sử dụng.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_4_build_operating_assets
patterns: [step_workspace, oipo_block, quality_gate, download_card]
objective: Có bộ context an toàn để agent hiểu cách đọc dữ liệu mà không cần public hóa dữ liệu thật.
input:
  - Source inventory.
  - KPI definitions.
  - Data handling rules.
process:
  - Ghi dictionary chỉ số.
  - Ghi nguồn và tần suất cập nhật.
  - Ghi giới hạn diễn giải.
  - Ghi dữ liệu không được đưa vào agent.
output: BI source pack template.
quality_gate:
  - Mỗi KPI có định nghĩa và owner.
  - Có rules cho dữ liệu thiếu hoặc trễ.
  - Không chứa dữ liệu thật trong guidebook public.
next_step_ref: s4_report_template
---

## Output mong muốn

Một template để người dùng tự điền trong workspace riêng, không phải trong app public này.
