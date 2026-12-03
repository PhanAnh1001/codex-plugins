# Summary First Docs for Codex

## Tóm tắt

Bản Codex 1.2.1 giữ sáu skill và ba template của plugin nguồn. Cài qua marketplace local một lần để dùng ở các repo trong cùng cấu hình người dùng. Đồng bộ: hook `post-commit` của `claude-plugins` chạy `scripts/codex_sync.py` ở chế độ port: mỗi file được gộp ba chiều (bản nguồn ở mốc `.codex-sync-base`, bản Codex hiện tại, bản nguồn mới) nên phần riêng cho Codex (mô tả ngắn, link skill tương đối) được giữ; file có dòng chú thích "Bản port tự động". Xung đột thì không ghi gì và báo lỗi để port tay. [Cách cập nhật](../README.md#cài-hoặc-làm-mới)

## Skill

- `structuring-documents`: tài liệu tóm tắt trước, chi tiết theo nhóm và nhánh.
- `citing-sources`: dẫn nguồn gốc, ngày dữ liệu và nhãn độ tin cậy.
- `documenting-solutions`: giải pháp đang áp dụng và mục lục.
- `documenting-features`: tính năng cho người dùng với trạng thái rõ ràng.
- `saving-research`: báo cáo, ghi chú nguồn và mục lục nghiên cứu.
- `reading-x-posts` đọc bài theo URL, tìm bài theo chủ đề và kiểm nội dung cần dẫn.

Manifest Codex ở [plugin.json](plugins/summary-first-docs/.codex-plugin/plugin.json);
marketplace local ở [.agents/plugins/marketplace.json](.agents/plugins/marketplace.json).
Các template nằm cạnh skill sử dụng chúng. Luật và đường dẫn dự án ưu tiên hơn mặc định.
Để đọc skill liên quan khi cần, mở `SKILL.md` của nó trong thư mục `skills/` cùng plugin;
không phụ thuộc tool `Skill` của Claude hay biến đường dẫn runtime của Claude.

## Nguồn và giấy phép

Nguồn: [claude-plugins/summary-first-docs](https://github.com/PhanAnh1001/claude-plugins/tree/b19c232af810a0c43a4baebd810cdb37398c09d2/summary-first-docs),
plugin 1.1.0; commit nguồn `b19c232af810a0c43a4baebd810cdb37398c09d2`.
Giấy phép chưa rõ: không suy diễn giấy phép từ việc source public; cần xác minh trước phát hành.
Bản chuyển chỉ rút gọn mô tả để hợp schema skill Codex, đổi tham chiếu invocation
và thêm manifest/marketplace; giữ nội dung workflow và template nguồn.

`reading-x-posts` dùng cùng nội dung với bản Claude và cùng tài liệu kỹ thuật chính thức của X. [Lịch sử phiên bản](CHANGELOG.md)

## Social listening

Quy trình đọc X được thử với các bài lộ trình robotics ngày 02–03/12/2026. Phần nhúng xác nhận URL và tác giả, trang thực hành xác nhận nội dung cần học. [Bài thực hành robotics](https://freerobotics.vercel.app/labs) · [oEmbed của X](https://docs.x.com/x-for-websites/oembed-api)
