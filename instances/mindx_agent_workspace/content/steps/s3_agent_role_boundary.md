---
id: s3_agent_role_boundary
type: step
version: 1.0.0
status: active
title: Định nghĩa vai trò agent
summary: Mô tả agent như một operator hỗ trợ báo cáo, không phải người ra quyết định.
source: docs/CONTENT_STRATEGY.md
owner: MindX product owner
last_updated: "2026-06-17"
review_required: true
stage_ref: stage_3_design_agent_workspace
patterns: [step_workspace, oipo_block, quality_gate, good_weak_compare]
objective: Có role boundary rõ để agent không vượt quyền hoặc tự phát hành báo cáo.
input:
  - Business outcome.
  - Reporting flow.
  - Quality risks.
process:
  - Viết agent mission bằng 2-3 câu.
  - Ghi việc agent được làm.
  - Ghi việc agent không được làm.
  - Ghi trigger cần human review.
output: Agent role and boundary statement.
quality_gate:
  - Có danh sách "agent can" và "agent must not".
  - Agent không tự thay đổi dữ liệu nguồn.
  - Agent không tự gửi bản cuối khi chưa được duyệt.
next_step_ref: s3_workspace_structure
---

## Good vs Weak

Good: "Agent tổng hợp số liệu, phát hiện lệch kế hoạch, tạo draft insight, và gửi reviewer kiểm tra."

Weak: "Agent quản lý toàn bộ BI và quyết định hành động thay team."
