---
name: new-agent-paseo
description: Đổi profile hybrid-hands của repo theo lựa chọn GPT, bật subagent native, rồi mở phiên Paseo "main brain" ở tab mới cùng workspace (phiên độc lập, không phải subagent); chọn loại agent GPT v1.0 (6.1 sol high), GPT v1.1 (6.2 sol high), Claude v1 hoặc Claude v2 (Opus high) và context mới hoặc mang context phiên hiện tại (bàn giao), hỏi người dùng nếu chưa nói rõ. Dùng khi người dùng gọi $new-agent-paseo hoặc nói "new agent paseo", "mở agent paseo", "mở phiên brain", "mở brain sol", "mở brain claude v1/v2", "đổi sang gpt-mono".
---

# new-agent-paseo

**Tóm tắt:** skill mỏng gọi script canonical `new-agent-paseo` của core
hybrid-hands (không sao chép logic). Script làm đủ 3 việc: đặt profile
`gpt-mono` cho GPT v1.0 hoặc `gpt-mono-v1.1` cho GPT v1.1, bật `ext_hand.native.claude/codex = auto`, mở phiên Paseo main
brain ở tab mới cùng workspace rồi kiểm phiên không có phiên cha. Lỗi trước khi
mở được phiên thì script tự khôi phục `.claude/hybrid-hands.json`. Skill LUÔN
truyền `--brain`; người dùng chưa nói rõ loại agent thì hỏi trước khi chạy.

## 1. Chọn agent và context

Phần người dùng đã nói rõ (ví dụ "mở agent claude v2", "GPT v1.1",
"context mới") thì dùng luôn, bỏ câu tương ứng. `gpt-v1` là bí danh của
GPT v1.0 nên cũng bỏ câu agent và phiên bản. Nếu chỉ nói "GPT" thì đã rõ
họ agent, chỉ hỏi phiên bản GPT và context còn thiếu trong cùng lượt.

Còn thiếu thì gọi NGAY tool `request_user_input` trong cùng lượt (không
viết tin nhắn hỏi trước, không đọc file hay chạy lệnh trước). Mỗi câu chỉ có
2–3 lựa chọn. Khi chưa rõ agent, hỏi họ agent và context còn thiếu:

```json
{"questions": [{"id": "agent", "header": "Agent",
  "question": "Mở agent Paseo nào?",
  "options": [
    {"label": "GPT (Recommended)", "description": "Chọn phiên bản GPT ở câu tiếp theo"},
    {"label": "Claude v1", "description": "claude-opus-5-5 high, tài khoản ~/.claude"},
    {"label": "Claude v2", "description": "claude-opus-5-5 high, tài khoản ~/.claude-hand"}]},
  {"id": "context", "header": "Context",
  "question": "Phiên mới mang context nào?",
  "options": [
    {"label": "Context mới (Recommended)", "description": "Không truyền thêm gì; phiên mới tự đọc AGENTS.md và bàn giao trong repo"},
    {"label": "Context phiên hiện tại", "description": "Viết bản bàn giao từ phiên này rồi gửi kèm cho phiên mới"}]}]}
```

Nếu chọn GPT và chưa rõ phiên bản thì hỏi tiếp câu dưới. Nếu người dùng đã
nói "GPT" từ đầu, dùng câu này ngay và ghép thêm câu context ở trên nếu
context còn thiếu. Context đã trả lời ở lượt trước thì không hỏi lại.

```json
{"questions": [{"id": "gpt_version", "header": "GPT",
  "question": "Mở phiên bản GPT nào?",
  "options": [
    {"label": "GPT v1.0 (Recommended)", "description": "gpt-6.1-sol high, gói ChatGPT chính, full-access"},
    {"label": "GPT v1.1", "description": "gpt-6.2-sol high, gói ChatGPT chính, full-access"}]}]}
```

Đủ agent, phiên bản (nếu là GPT) và context thì câu trả lời là xác nhận,
chạy luôn không hỏi lại; huỷ hoặc trả lời ngoài các lựa
chọn thì báo "Không mở agent" rồi dừng. Chỉ khi phiên không có tool
`request_user_input` mới hỏi bằng một tin nhắn ngắn, kèm gợi ý lần sau gọi
thẳng `$new-agent-paseo gpt v1.0 context mới` và cách bật hộp chọn:
`codex features enable default_mode_request_user_input` (rồi mở phiên mới).
Ánh xạ lựa chọn:

| Lựa chọn | Tham số | Brain |
|---|---|---|
| GPT v1.0 | `--brain gpt-v1.0` | gpt-6.1-sol high, provider Paseo codex |
| GPT v1.1 | `--brain gpt-v1.1` | gpt-6.2-sol high, provider Paseo codex |
| Claude v1 | `--brain claude-v1` | claude-opus-5-5 high, tài khoản v1 |
| Claude v2 | `--brain claude-v2` | claude-opus-5-5 high, tài khoản v2 |
| Context mới | `--context new` | không truyền thêm gì |
| Context phiên hiện tại | `--context-file FILE` | gửi kèm bàn giao (mục 1a) |

### 1a. Bàn giao khi chọn context phiên hiện tại

Ghi file `/tmp/new-agent-paseo-<YYYYMMDD-HHMMSS>.md` (≤ 100 000 byte, thường
1–3 trang), tiếng Việt, mở đầu bằng tóm tắt, theo thứ tự: (1) mục tiêu và yêu
cầu gần nhất của người dùng, (2) đã xong: commit/SHA, file, kết quả test thật,
(3) đang dở, (4) quyết định đã chốt và luật người dùng nhắc trong phiên, (5) việc
tiếp theo đề xuất, (6) lưu ý: file của phiên khác không được đụng, chỗ dễ sai.
Không chép secret, token, `.env`, dữ liệu cá nhân khách hay transcript thô.

## 2. Resolve script

- Resolve core `hand-ext` theo thứ tự: cờ người dùng đưa, rồi env
  `HYBRID_HANDS_CORE_CLI`, rồi
  `~/app/claude-plugins/hybrid-hands/plugins/hybrid-hands/bin/hand-ext`.
  Không dùng PATH fallback.
- `ABS_SCRIPT` = `$(dirname CORE_HAND_EXT)/new-agent-paseo` (đường dẫn tuyệt
  đối). Không có file đó thì dừng và báo, không tự làm thay.

## 3. Chạy đúng một lệnh

Đổi lời người dùng thành tham số rồi chạy tại repo đang làm việc:

```text
ABS_SCRIPT --cwd ABS_REPO --brain BRAIN [--context new | --context-file FILE] [tham số khác]
```

- Không tự làm lại từng bước bằng tay, không sửa script khi lỗi; in nguyên
  thông báo lỗi cho người dùng.
- Lệnh cần gọi daemon Paseo cục bộ và ghi `.claude/hybrid-hands.json`: sandbox
  chặn thì xin quyền chạy escalated (ngoài sandbox).

## 4. Tham số

| Tham số | Ý nghĩa |
|---|---|
| `--brain gpt-v1.0\|gpt-v1.1\|claude-v1\|claude-v2` | Bắt buộc với skill (không có thì script báo lỗi khi stdin không phải TTY). Bí danh cũ: `gpt-v1`/`gpt`/`sol` = `gpt-v1.0`, `v1`/`v2` = `claude-v1`/`claude-v2`. |
| `--context new\|current` | `new` (mặc định): không truyền gì thêm. `current`: cần `--context-file`. |
| `--context-file FILE` | Bàn giao ≤ 100 000 byte, gửi kèm cuối tin nhắn đầu của phiên mới; ngầm `--context current`. |
| `--model M`, `--effort E` | Ghi đè model hoặc mức thinking. |
| `--workspace WKS_ID` | Chọn workspace Paseo; bỏ trống thì script tự tìm theo phiên gọi hoặc `cwd`. |
| `--prompt "..."` | Việc đầu tiên giao cho brain. |
| `--title "..."` | Tên tab. |
| `--cwd DIR` | Repo nhận profile (luôn truyền `ABS_REPO`). |
| `--dry-run` | Chỉ in các bước, không ghi cấu hình, không mở phiên. |

## 5. Sau khi chạy

- Báo agentId, provider/model và context đã gửi (mới hoặc đường dẫn bàn giao) của phiên mới; phiên mới không báo kết quả về
  phiên đang gọi.
- Profile mới áp dụng cho phiên mở sau.
- Nhắc commit `.claude/hybrid-hands.json` theo luật repo.
- Quay lại: `hand-ext profile set claude-mono`.

## 6. Nguồn và Social listening

Chỉ dẫn trực tiếp của chủ dự án ngày 29/11/2026: tách GPT v1.0/v1.1;
GPT v1.1 dùng brain 6.2 sol high và code 6.2 sol medium. Collect vẫn là
6.1 terra low; tài khoản Codex vẫn v1. Script canonical đặt profile, skill
không tự viết logic routing. Đây là lựa chọn cấu hình, chưa đo hiệu năng.
