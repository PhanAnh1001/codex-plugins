# Changelog

## Tóm tắt

Bản 1.2.1 bổ sung hướng dẫn đọc nhiều bài X theo tài liệu oEmbed; gói Codex đồng bộ tự động ở chế độ port.

## 1.2.1 — 2026-12-03

- Đồng bộ tự động ở chế độ port từ claude-plugins (mốc `.codex-sync-base`); mỗi file có dòng chú thích "Bản port tự động".
- Đồng bộ ghi chú hạn mức oEmbed, bỏ link trùng, dùng `cache_age` và xử lý HTTP 429 từ bản Claude. [Tài liệu oEmbed của X](https://docs.x.com/x-for-websites/oembed-api)

## 1.2.0 — 2026-12-03

- Ported from `claude-plugins: summary-first-docs/plugins/summary-first-docs/skills/reading-x-posts/SKILL.md` (`1126b4c`). Hai bản giữ cùng nội dung skill. Codex dùng manifest và cơ chế cài plugin riêng.

## 1.1.0 — 2026-11-17

- Chuyển năm skill và ba template từ Claude sang gói Codex.
- Thêm manifest, marketplace local; rút gọn mô tả cho schema skill Codex.
- Giữ nguyên workflow nguồn; không thêm hook hay cài đặt toàn cục.
