---
id: s5_quality_check
type: step
version: 1.0.0
status: active
title: Kiểm tra chất lượng
summary: Kiểm tra số liệu, insight, hành động đề xuất và cách agent xử lý thiếu dữ liệu.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_5_validate_weekly_run
patterns: [step_workspace, oipo_block, quality_gate, good_weak_compare]
objective: Có QA checklist để reviewer đánh giá draft report nhất quán.
input:
  - Draft report.
  - Source pack.
  - Quality risks.
process:
  - Kiểm tra số liệu chính.
  - Kiểm tra insight có evidence.
  - Kiểm tra action có rõ owner hoặc follow-up.
  - Ghi lỗi cần sửa trong workspace.
output: QA result and correction list.
quality_gate:
  - Không có số liệu không truy xuất được nguồn.
  - Không có insight suy diễn quá mức.
  - Mọi action đều có điều kiện hoặc owner.
next_step_ref: s5_escalation_path
---

## Good vs Weak

Good: "Pipeline giảm 12% so với tuần trước; cần kiểm tra nhóm nguồn A vì contribution giảm mạnh."

Weak: "Pipeline giảm do team follow-up chưa tốt."
