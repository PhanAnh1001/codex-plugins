# Goal Rotation cho Codex

## Tóm tắt

Plugin cung cấp skill `session-handoff` để ghi tiến độ Goal và tiếp tục ở phiên Codex khác. Thư mục `plugins/goal-rotation/skills/` và version trong manifest là bản sinh tự động từ plugin Claude `goal-rotation` (repo `claude-plugins`), không sửa tay. Người bảo trì có thể kiểm tra gói bằng marketplace local trong thư mục Codex tạm.

## Sử dụng và kiểm tra gói

Sau khi cài plugin, chọn skill `$goal-rotation:session-handoff` trong Codex để lưu tiến độ hoặc tiếp tục Goal. Skill dùng cấu hình và resolver của dự án để tìm hồ sơ Goal. Paseo điều phối việc luân chuyển phiên.

Từ thư mục `goal-rotation/` của repo này, có thể kiểm tra marketplace, cài và liệt kê phiên bản bằng CLI với thư mục tạm, không dùng cấu hình hay thông tin đăng nhập của phiên đang dùng.

```sh
python3 - <<'PY'
import os
import subprocess
import tempfile
from pathlib import Path

package = Path.cwd()
with tempfile.TemporaryDirectory(prefix="goal-rotation-codex-") as test_home:
    codex_home = Path(test_home) / "codex"
    codex_home.mkdir()
    test_env = {
        "PATH": os.environ["PATH"],
        "HOME": test_home,
        "CODEX_HOME": str(codex_home),
    }
    commands = [
        ["plugin", "marketplace", "add", str(package), "--json"],
        ["plugin", "add", "goal-rotation@goal-rotation-local", "--json"],
        ["plugin", "list", "--json", "--marketplace", "goal-rotation-local"],
    ]
    for args in commands:
        subprocess.run(["codex", *args], cwd=test_home, env=test_env, check=True)
PY
```

## Đồng bộ skill

Nguồn chuẩn là `claude-plugins: goal-rotation/plugins/goal-rotation/skills/session-handoff`. Từ 0.1.2, mỗi commit sửa nguồn đó chạy hook `post-commit` của `claude-plugins` (`scripts/codex_sync.py`): chép skill kèm dòng chú thích nguồn trong từng file, đặt version bằng bản Claude, cài lại trong Codex và commit thư mục skill cùng manifest ở repo này; `pre-push` push repo này. Kiểm lệch từ checkout `claude-plugins`: `python3 scripts/codex_sync.py goal-rotation --check`. [Repo claude-plugins](https://github.com/PhanAnh1001/claude-plugins)

## Social listening

Phạm vi đóng gói theo yêu cầu trực tiếp của chủ dự án ngày 30/11/2026 về việc dùng chung skill bàn giao Goal trên Claude và Codex.
