# naming-conventions (Codex)

## Tóm tắt

Marketplace `naming-conventions-local` chứa plugin Codex `naming-conventions`, bản sinh tự động của plugin
Claude cùng tên. Một skill: `$naming-conventions:english-names` — mọi tên máy đọc (định danh code, bảng và
cột DB, khoá JSON lưu trữ, khoá trường trong mẫu, mã, slug, tên file) là tiếng Anh; chữ tiếng Việt chỉ ở
nhãn, gợi ý, thông báo, tài liệu; không phiên âm nhãn tiếng Việt làm khoá.

## 1. Cài hoặc làm mới

Từ root checkout `codex-plugins`:

```sh
codex plugin marketplace add ./naming-conventions --json
codex plugin add naming-conventions@naming-conventions-local --json
codex plugin list --marketplace naming-conventions-local --json
```

## 2. Nguồn chuẩn

Không sửa `plugins/naming-conventions/skills/` và version ở đây: chúng được sinh từ
`claude-plugins/naming-conventions/plugins/naming-conventions/` bởi `claude-plugins/scripts/codex_sync.py`.
Hook `post-commit` của `claude-plugins` tự chép, đặt version, chạy `codex plugin add`, kiểm cache và commit
các đường dẫn này ở đây; hook `pre-push` push `main` của repo này. Lịch sử thay đổi xem CHANGELOG bên Claude.
