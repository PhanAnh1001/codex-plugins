# Changelog

## Tóm tắt

Bản 0.12.1 thêm skill `onedrive` (`dw onedrive`, Graph hoặc thư mục đồng bộ) và chuyển sang đồng bộ tự động ở chế độ port từ claude-plugins.

### 0.12.1 — 2026-12-03

- Port từ Claude dev-workflow 0.12.1: skill `onedrive`, script `onedrive.py`, `od_*.py`, test `test_onedrive_*`, mục `[onedrive]` trong `dw_config.py` và template cấu hình; đường dẫn cấu hình đổi sang `.codex/dev-workflow.toml` (giữ `.claude`).
- Version Codex theo version nguồn; `scripts/codex_sync.py` gộp ba chiều từ mốc `.codex-sync-base`, giữ phần riêng cho Codex.

### 0.10.2 — 2026-11-17

- Port 14 skills/templates/helpers từ Claude dev-workflow 0.10.1; manifest và SessionStart cho Codex.
- Thêm cấu hình .codex với fallback .claude; không kèm Jira plugin, thay tool browser/resume bằng capability đang có.
- Thêm kiểm hook cho repo có/không cấu hình và input lỗi.
