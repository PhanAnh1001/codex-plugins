# Dev Workflow for Codex

## Tóm tắt

Port 15 skill (thêm `onedrive`), template và helper của `dev-workflow` 0.12.1 sang Codex; version Codex theo version nguồn. Không kèm plugin Jira hoặc credential.

Nguồn: repo cục bộ `claude-plugins/dev-workflow/plugins/dev-workflow`, v0.12.1; giấy phép chưa rõ (không tự gán giấy phép). Đồng bộ: hook `post-commit` của `claude-plugins` chạy `scripts/codex_sync.py` ở chế độ port: mỗi file được gộp ba chiều (bản nguồn ở mốc `.codex-sync-base`, bản Codex hiện tại, bản nguồn mới) nên phần riêng cho Codex được giữ; file có dòng chú thích "Bản port tự động". Xung đột thì không ghi gì và báo lỗi để port tay.

## Nạp và cấu hình

Marketplace: `.agents/plugins/marketplace.json`; plugin: `plugins/dev-workflow/.codex-plugin/plugin.json`. Cài bằng công cụ plugin chính thức rồi duyệt hook theo giao diện runtime. Package không tự sửa cấu hình global hay tự duyệt hook.

SessionStart đọc JSON stdin (`cwd`), tìm cấu hình từ cwd lên cha, ưu tiên `.codex/dev-workflow.toml` tại cùng cấp, sau đó tương thích `.claude/dev-workflow.toml`. Không có cấu hình: không xuất context. Cấu hình lỗi: chỉ cảnh báo, không nạp quy tắc. Có cấu hình hợp lệ: xuất chỉ dẫn cùng toàn bộ skill dev-triage vào developer context. Các helper tự tìm root qua file thực thi; trong skill, đặt `DEV_WORKFLOW_ROOT` từ vị trí skill đã nạp. Biến này không phải biến môi trường do Codex cung cấp.

Tạo cấu hình repo khi đã được giao bootstrap bằng template `plugins/dev-workflow/templates/dev-workflow.example.toml`. Không tự bật workflow ở mọi repo. `plan-status` vẫn giữ đường dẫn cấu hình `.claude/plan-status.toml` và GitHub Action upstream để tương thích các repo hiện tại; action là dependency ngoài package, chưa xác minh thực thi mạng trong lượt port này.

`dw onedrive` đọc mục `[onedrive]` của cùng file cấu hình (`.codex/dev-workflow.toml` hoặc `.claude/dev-workflow.toml`).

Jira chỉ hoạt động khi người dùng kết nối công cụ Jira hỗ trợ thao tác cần dùng; nếu thiếu, báo bỏ qua phần Jira và tiếp tục phần local độc lập. Browser/scheduler/agent-resume dùng capability thực sự hiện có, không giả định tool Claude.

## Hợp đồng hook

Đã đọc 2026-11-17: [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins) quy định `PLUGIN_ROOT`, mặc định `hooks/hooks.json`; [Hooks](https://learn.chatgpt.com/docs/hooks) quy định JSON stdin, `cwd`, SessionStart và stdout văn bản thêm developer context. Hook dùng wrapper chọn Python >=3.11, fail-open, không mạng; input giới hạn 64 KiB, context limit 14.000 ký tự. Không kèm hook PreToolUse(Skill) vì Codex không dùng API Skill của Claude.

## Social listening

Đọc 2026-11-17: [openai/codex #54353](https://github.com/openai/codex/issues/54353) (2026-10-15): người dùng báo SessionStart thiếu ở app-server dù CLI chạy. [#35863](https://github.com/openai/codex/issues/35863) (2026-07-29): Desktop thấy hook nhưng không chạy. Đây là báo cáo người dùng, chưa kiểm chứng lại trong môi trường hiện tại; vì vậy kiểm helper riêng không được coi là bằng chứng phiên Desktop/app-server đã nhận context. Cần mở phiên mới và kiểm context sau cài/duyệt hook; có thể gọi `$dev-triage` thủ công nếu runtime không phát sự kiện.

## Kiểm chứng

`python3 -m unittest discover -s dev-workflow/tests` từ root codex-plugins. Kiểm skill bằng `skill-creator/scripts/quick_validate.py` cho từng thư mục skill. Cài đặt và nghiệm thu phiên mới do phiên điều phối thực hiện, ngoài phạm vi package này.
