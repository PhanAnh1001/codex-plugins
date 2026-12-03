# machine-guard (Codex)

## Tóm tắt

Marketplace `machine-guard-local` chứa plugin Codex `machine-guard`, bản sinh tự động của plugin Claude cùng
tên. Hai skill: `$machine-guard:safe-search` (tìm an toàn bộ nhớ, `scripts/mem_guard.py` đặt trần RAM cho
lệnh nặng) và `$machine-guard:panic-diagnosis` (`scripts/panic_report.py` tóm tắt panic macOS). Ra đời sau
panic ngày 02/12/2026 do một `git grep -IlEi … HEAD` trên 20 repo do Codex chạy làm cạn bộ nhớ máy 8 GB.
Luật tương ứng nằm trong `~/.codex/AGENTS.md`.

## 1. Cài hoặc làm mới

Từ root checkout `codex-plugins`:

```sh
codex plugin marketplace add ./machine-guard --json
codex plugin add machine-guard@machine-guard-local --json
codex plugin list --marketplace machine-guard-local --json
```

## 2. Nguồn chuẩn

Không sửa `plugins/machine-guard/skills/` và version ở đây: chúng được sinh từ
`claude-plugins/machine-guard/plugins/machine-guard/` bởi `claude-plugins/scripts/codex_sync.py`. Hook
`post-commit` của `claude-plugins` tự chép, đặt version, chạy `codex plugin add`, kiểm cache và commit các
đường dẫn này ở đây; hook `pre-push` push `main` của repo này. Lịch sử thay đổi xem CHANGELOG bên Claude.
