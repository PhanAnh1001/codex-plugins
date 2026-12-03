# Changelog

## Tóm tắt

Release 0.7.0 thêm mục `SKILL BẮT BUỘC` vào brief và yêu cầu hand báo bằng
chứng nạp từng skill, theo hybrid-hands Claude 0.75.0. Chỉ thay source, không
chứng nhận cài/runtime.

## 0.7.0 — 2026-12-03

- Skill `hybrid-hands`: brief có mục `SKILL BẮT BUỘC`; hand trả bằng chứng nạp
  từng skill; thiếu bằng chứng thì brain coi kết quả chưa đạt.
- `install_agents.py`: agent sinh ra (`hybrid-code`, `hybrid-collect-*`) có
  thêm luật nạp skill bắt buộc và báo bằng chứng.
- Đã chạy bridge `profile`/`pick` với core 0.75.0: schema không đổi.
- Nguồn: hybrid-hands Claude 0.75.0 (`5b926fb`).

## 0.6.0 — 2026-12-01

- Thêm đoạn luật DB/container test vào `skills/hybrid-hands/SKILL.md`, cùng
  nội dung luật `DB/CONTAINER TEST` của hybrid-hands Claude 0.74.0.
- Nguồn: chỉ dẫn trực tiếp của chủ dự án ngày 01/12/2026.

## 0.5.0 — 2026-11-29

- Đổi nhãn GPT cũ thành GPT v1.0; thêm GPT v1.1 qua `--brain gpt-v1.1`.
  Skill giữ bước hỏi agent/context và gọi script canonical.
- Bridge nhận `gpt-mono-v1.1` và `claude-mono-v2`, giữ schema/guard/status.
  Generator tiếp tục lấy model/effort từ payload core, không có bảng riêng.
- Nguồn và Social listening: chỉ dẫn trực tiếp chủ dự án ngày 29/11/2026;
  chưa đo hoặc kết luận hiệu năng.

## 0.4.0 — 2026-11-26

- `$new-agent-paseo` hỏi thêm câu Context trong cùng hộp chọn: "Context mới"
  (không truyền thêm gì) hoặc "Context phiên hiện tại" (skill viết bàn giao vào
  `/tmp/new-agent-paseo-*.md` rồi chạy với `--context-file`, script gửi kèm vào
  tin nhắn đầu của phiên mới). Cần core hybrid-hands 0.71.0.

## 0.3.1 — 2026-11-25

- `$new-agent-paseo`: chưa rõ loại agent thì gọi ngay `request_user_input`
  với một câu ba lựa chọn soạn sẵn (GPT v1, Claude v1, Claude v2) để Codex hiện
  hộp chọn thay vì hỏi bằng tin nhắn. Codex 0.169.1 chỉ có tool này ở chế độ
  Default khi bật `codex features enable default_mode_request_user_input`
  (đang phát triển); thiếu tool thì skill hỏi bằng tin nhắn và gợi ý cách bật.

## 0.3.0 — 2026-11-25

- Đổi tên skill `$open-gpt-brain` thành `$new-agent-paseo`, gọi script canonical
  `new-agent-paseo`; tên cũ `$open-gpt-brain` không còn.
- Thêm bước chọn loại agent (GPT v1, Claude v1, Claude v2): chưa nói rõ thì hỏi
  người dùng; skill luôn truyền `--brain`.

## 0.2.1 — 2026-11-25

- Source-only: hand mặc định không commit/push; chỉ packet rõ ràng của brain
  cấp quyền theo repository/action/branch và remote cho push, luôn giữ luật
  ưu tiên cao hơn/runtime ban. Không cài hay reload runtime hiện tại.

- Nạp đầy đủ skill qua hook Codex SessionStart startup/resume, resolve từ plugin
  thực tế; bỏ qua payload sai và subagent, lỗi đọc skill không chặn phiên.
- Giữ profile/pick và cài agent theo luồng hiện có; không sửa hook global.
- Soạn ngày 17/11/2026 ở thư mục chính dưới tên 0.1.1, chưa commit; đưa lên trên 0.2.0 và commit ngày 25/11/2026.

## 0.2.0 — 2026-11-25

- Thêm skill `$open-gpt-brain`: gọi script canonical `open-gpt-brain` cạnh
  core `hand-ext` (không sao chép logic) để đổi profile sang gpt-mono, bật
  subagent native và mở phiên Paseo main brain (GPT sol hoặc Claude v1/v2).

## 0.1.0 — 2026-11-16

- Thêm skill `$hybrid-hands` và metadata UI cho workflow profile/pick,
  kiểm guard, capability account và model/effort runtime trước delegation.
- Thêm bridge mỏng gọi JSON core; core tiếp tục quyết định policy và routing.
- Thêm generator agent có dry-run, tên riêng và bảo vệ tên không thuộc quản lý;
  model/effort lấy từ core, không duy trì bảng riêng.
- Ghi luật brief dữ liệu và tách source, discovery, native invocation cùng
  home/version/path runtime trong bàn giao.
- Ghi contract cài local qua CLI Codex 0.169.0 với compatibility manifest,
  marketplace/add/list theo từng home và cập nhật bằng tăng version rồi add lại.
- Generator chỉ sinh row provider Codex từ profile; generation không xác nhận
  native eligibility. Release đầu không có hook tự inject; cài đặt, discovery
  và native invocation ở home thật cần evidence riêng.
