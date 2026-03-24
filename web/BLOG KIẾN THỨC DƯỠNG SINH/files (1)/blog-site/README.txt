TÂM ĐẠO Y QUÁN — Cụm Blog Kiến Thức & Dưỡng Sinh
====================================================
28 files: 27 HTML + 1 CSS + README

DANH SÁCH FILE
────────────────────────────────────────────────────

blog-knowledge.css          CSS dùng chung toàn cụm (54KB)

TRANG CHA
  cam-nang.html             /cam-nang — Hub điều hướng chính

NHÓM A: THEO VẤN ĐỀ SỨC KHỎE
  van-de-suc-khoe.html      Group hub A
  mat-ngu-giac-ngu.html     Hub A2 Mất ngủ
  tieu-hoa-ty-vi.html       Hub A3 Tiêu hóa
  met-moi-khi-huyet.html    Hub A4 Mệt mỏi
  cang-thang-lo-au.html     Hub A5 Căng thẳng
  dau-nhuc-co-xuong-khop.html Hub A6 Đau nhức
  phu-nu-trung-nien-noi-tiet.html Hub A7 Phụ nữ

NHÓM B: HIỂU CƠ THỂ
  hieu-co-the.html          Hub B1

NHÓM C: DƯỠNG SINH 4 TRỤ CỘT
  duong-sinh.html           Hub C1
  duong-sinh-an-uong.html   Trụ 1 Ăn uống
  duong-sinh-sinh-hoat.html Trụ 2 Sinh hoạt
  duong-sinh-van-dong.html  Trụ 3 Vận động
  duong-sinh-cam-xuc.html   Trụ 4 Cảm xúc

NHÓM D: THEO MÙA
  theo-mua.html             Hub D1
  mua-xuan.html             Mùa Xuân
  mua-ha.html               Mùa Hạ
  mua-thu.html              Mùa Thu
  mua-dong.html             Mùa Đông

NHÓM E: THEO NHÓM NGƯỜI
  theo-nhom-nguoi.html      Hub E1
  phu-nu-35-50.html         Phụ nữ 35–50
  nam-cong-so.html          Nam công sở
  nguoi-nha-hoi-thay.html   Người nhà hỏi thay

NHÓM F: BRIDGE & RESOURCE
  bat-dau-tu-dau.html       Bridge: Bắt đầu từ đâu
  cam-nang-tai-ve.html      Resource: PDF cẩm nang
  wellness-circle.html      Community: Wellness Circle

ARTICLE TEMPLATE
  article-pillar.html       Template bài viết pillar/cluster đầy đủ

THIẾU ẢNH CẦN BỔ SUNG (ưu tiên cao)
────────────────────────────────────────────────────
1. Ảnh chân dung Thu Phong → dùng thay logo trong author-box
2. Ảnh thumbnail cho 7 hub vấn đề sức khỏe
3. Ảnh hero theo mùa (4 ảnh)
4. Ảnh pillar card cho mỗi hub con

LIÊN KẾT NỘI BỘ CẦN KIỂM TRA
────────────────────────────────────────────────────
- Link sang cụm "Về Tâm Đạo" dùng prefix "../about-index.html"
- Link sang cụm "Dịch vụ" dùng prefix "../dich-vu/"
- Điều chỉnh prefix theo cấu trúc thư mục thực tế khi deploy

TÍCH HỢP CMS ƯU TIÊN
────────────────────────────────────────────────────
1. cam-nang.html → dynamic: block "bài theo mùa hiện tại"
2. *-giac-ngu.html các hub → dynamic: listing cluster articles
3. cam-nang-tai-ve.html → dynamic: PDF library
4. article-pillar.html → template cho CMS article type

SCHEMA ĐẶUNG KÝ (cần inject vào <head>)
────────────────────────────────────────────────────
Hub pages:   WebPage + BreadcrumbList + ItemList
Pillar/Cluster: Article + MedicalWebPage + FAQPage
Seasonal:    Article + HowTo
FAQ page:    Article + FAQPage
Author:      Person (Thu Phong) + Organization (Tâm Đạo Y Quán)

HOTLINE: 0969.568.886 | tamdaoyquan.com
