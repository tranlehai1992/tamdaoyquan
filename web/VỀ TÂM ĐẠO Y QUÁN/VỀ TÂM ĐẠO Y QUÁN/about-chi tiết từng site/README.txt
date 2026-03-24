TÂM ĐẠO Y QUÁN — Cụm trang "Về Chúng Tôi"
============================================
18 trang HTML tĩnh + 1 file CSS dùng chung

CẤU TRÚC FILE
─────────────────────────────────────────
about.css                    CSS dùng chung — design tokens, components
about-index.html             HUB / Trang cha điều hướng

NHÓM 1: NỀN THƯƠNG HIỆU
  gioi-thieu.html
  cau-chuyen-thuong-hieu.html
  triet-ly-thuong-hieu.html
  gia-tri-cot-loi.html

NHÓM 2: CON NGƯỜI / THẨM QUYỀN
  bac-si-thu-phong.html
  doi-ngu-chuyen-mon.html
  doi-ngu-dong-hanh.html
  khong-gian-phong-kham.html

NHÓM 3: CHUẨN MỰC / ĐẠO NGHỀ
  nguyen-tac-hanh-nghe.html
  tam-dao-khong-lam.html
  vi-sao-chon-tam-dao.html

NHÓM 4: CÁCH LÀM NGHỀ
  phuong-phap-tiep-can.html
  quy-trinh-kham-va-dong-hanh.html
  faq-ve-tam-dao.html

NHÓM 5: GẮN BÓ THƯƠNG HIỆU
  cong-dong-tam-dao.html
  dong-hanh-cung-gia-dinh.html
  thu-vien-song-khoe.html

VỊ TRÍ CẦN THAY ẢNH THẬT
─────────────────────────────────────────
Tất cả .img-placeholder cần được thay bằng ảnh thật.
Xem alt="" trên mỗi placeholder để biết ảnh cần chụp.

Ưu tiên cao nhất:
1. bac-si-thu-phong.html — ảnh chân dung + ảnh làm việc
2. about-index.html — ảnh Thu Phong (block cuối)
3. khong-gian-phong-kham.html — ảnh 3 phòng
4. vi-sao-chon-tam-dao.html — ảnh 5 cặp nội dung
5. gioi-thieu.html — ảnh không gian tổng quát

TÍCH HỢP CMS (ưu tiên)
─────────────────────────────────────────
1. bac-si-thu-phong.html — phần "Hành trình chuyên môn"
2. cau-chuyen-thuong-hieu.html — toàn bộ nội dung (cần Thu Phong duyệt)
3. thu-vien-song-khoe.html — listing bài viết → dynamic
4. faq-ve-tam-dao.html → dynamic accordion từ CMS

FONTS
─────────────────────────────────────────
Cormorant Garamond (display/serif) — Google Fonts
Be Vietnam Pro (body/UI) — Google Fonts
Cần kết nối internet lần đầu load. Sau đó cache hoặc self-host.

MÀU SẮC CHÍNH
─────────────────────────────────────────
--c-bg: #FAFAF5       Background
--c-ink: #2A1F14      Ink / text chính
--c-gold: #C4922A     Gold / accent
--c-sage: #3B5E34     Sage green / secondary
--c-red: #B5341A      Red / cảnh báo

LƯU Ý TRIỂN KHAI
─────────────────────────────────────────
- Tất cả link nội bộ hiện dùng tên file .html
- Khi chuyển sang CMS, cần đổi thành URL slug tương ứng
- Trang nào cần disclaimer y tế đã có sẵn trong footer
- #zalo href cần thay bằng link Zalo thật: https://zalo.me/0969568886
