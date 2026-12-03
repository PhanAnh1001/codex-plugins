#!/bin/bash
# Bản port tự động từ claude-plugins: dev-workflow/plugins/dev-workflow/scripts/session-start.sh. Phần chung sửa ở nguồn đó; chỉ sửa ở đây phần riêng cho Codex.
# Codex SessionStart: fail-open, local only, stdout becomes developer context.
case "${BASH_SOURCE[0]}" in
  */*) SCRIPTS_DIR="${BASH_SOURCE[0]%/*}" ;;
  *) SCRIPTS_DIR="." ;;
esac
. "$SCRIPTS_DIR/_pick_python.sh" 2>/dev/null || exit 0
dw_pick_python || exit 0
"${DW_PYTHON[@]}" "$SCRIPTS_DIR/session_start.py" || true
exit 0
