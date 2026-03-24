"""content_dv.py — Cụm Dịch vụ (19 trang)
Source: NoiDung_Website_DichVu_docx.pdf + TamDaoYQuan_KienTrucDichVu + TamDao_LoTrinh_DieuTri
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_site import register, rel_path, build_hero, build_soft_cta, DISCLAIMER
from content_shared import *
from site_config import PAGES, BRAND

Z = BRAND["zalo"]
P = BRAND["phone"]

def dv_cta(from_file, extra=None):
    base = [
        ("bl_hub", "🔬", "Hiểu bệnh", "Đọc cơ chế trước khi chọn dịch vụ"),
        ("dv_bat_dau", "🧭", "Bắt đầu từ đâu?", "Chưa biết chọn dịch vụ nào"),
        ("lh_hub", "💬", "Liên hệ", "Trao đổi trước — không áp lực"),
    ]
    paths = extra + base[len(extra):] if extra else base
    return build_soft_cta(from_file, paths[:3])

def dv_hero(h1, em, sub, light=False):
    return build_hero(h1, em, sub, eyebrow="Dịch vụ · Tâm Đạo Y Quán", dark=not light)

# ══ HUB DỊCH VỤ ══════════════════════════════════════════
@register("dv_hub")
def c(from_file):
    lo_trinh_href = rel_path(from_file, "dv_lo_trinh")
    tri_lieu_href = rel_path(from_file, "dv_tri_lieu")
    ds_href = rel_path(from_file, "dv_duong_sinh")
    theo_vd_href = rel_path(from_file, "dv_theo_van_de")
    bat_dau_href = rel_path(from_file, "dv_bat_dau")
    wellness_href = rel_path(from_file, "dv_wellness")

    nhom_cards = [
        (lo_trinh_href,"📋","Khám & Lộ trình điều trị","Biện chứng cá nhân, phác đồ riêng, theo dõi định kỳ. C1 · C2 · C3 · D1.","Xem lộ trình"),
        (tri_lieu_href,"🔮","Trị liệu không dùng thuốc","Châm cứu, cứu ngải, xoa bóp bấm huyệt, giác hơi. 250–600k/buổi.","Xem trị liệu"),
        (ds_href,"🌿","Dưỡng sinh cá nhân hóa","4 trụ cột Ăn–Ngủ–Vận động–Cảm xúc theo thể bệnh và mùa. 390–790k/gói.","Xem dưỡng sinh"),
        (theo_vd_href,"🔍","Tìm theo vấn đề sức khỏe","Không biết tên dịch vụ? Chọn từ vấn đề đang gặp — sẽ được gợi ý phù hợp.","Tìm theo vấn đề"),
        (bat_dau_href,"🧭","Tôi nên bắt đầu từ đâu?","Chưa biết mình cần gì? Trả lời 3 câu hỏi để tìm điểm khởi đầu phù hợp.","Tìm điểm bắt đầu"),
        (wellness_href,"🤝","Wellness Circle","Cộng đồng duy trì sức khỏe dài hạn. 0–790k/tháng.","Tham gia"),
    ]
    cards = "".join(hub_card(href, icon, title, desc, lt) for href, icon, title, desc, lt in nhom_cards)

    van_de_items = [
        ("dv_mat_ngu","🌙","Mất ngủ – Khó ngủ"),
        ("dv_met_moi","⚡","Mệt mỏi – Khí huyết kém"),
        ("dv_tieu_hoa","🫁","Tiêu hóa kém – Đầy bụng"),
        ("dv_stress","🧠","Căng thẳng – Lo âu – Stress"),
        ("dv_phu_nu","🌸","Phụ nữ trung niên kiệt sức"),
        ("dv_dau_nhuc","🦴","Đau nhức cơ xương khớp"),
    ]
    chips = "".join(f'<a href="{rel_path(from_file, k)}" style="display:inline-flex;align-items:center;gap:6px;padding:10px 18px;border-radius:20px;background:var(--white);border:1.5px solid var(--cream-2);font-size:.82rem;color:var(--ink-2);text-decoration:none;font-weight:500;">{icon} {label}</a>'
                    for k, icon, label in van_de_items)

    return dv_hero("Không phải ai bệnh giống nhau —", "cũng cần chữa giống nhau",
        "Mỗi người được biện chứng riêng, xây phác đồ riêng và theo dõi riêng. Không có công thức chung cho hai người khác nhau.") + \
    f'''<section class="section section--white"><div class="wrap">
<div class="section-header sr"><div class="eyebrow">4 nhóm dịch vụ</div><h2 class="section-title sr d1">Tâm Đạo hỗ trợ theo hình thức nào?</h2></div>
<div class="hub-grid sr d1">{cards}</div>
<div style="background:var(--pale);border:1px solid var(--cream-2);border-radius:var(--r-xl);padding:var(--s6);margin-top:var(--s7);" class="sr d2">
  <div class="section-header section-header--center" style="margin-bottom:var(--s4);"><div class="eyebrow">Bắt đầu từ triệu chứng</div><h3 class="section-title" style="font-size:1.2rem;margin-top:8px;">Biết mình đang gặp gì? Tìm ngay</h3></div>
  <div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;">{chips}</div>
</div>
<div style="background:var(--ink);border-radius:var(--r-xl);padding:var(--s6) var(--s8);margin-top:var(--s7);display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:var(--s4);" class="sr d3">
  <div><div class="eyebrow eyebrow--pale" style="margin-bottom:8px;">Chưa biết bắt đầu từ đâu?</div><p style="font-family:var(--f-serif);font-size:1.1rem;color:var(--cream);font-style:italic;font-weight:300;max-width:480px;">\"Bạn không cần biết mình bị gì trước khi gặp chúng tôi. Chỉ cần biết mình đang không ổn — chúng tôi sẽ cùng tìm ra điểm bắt đầu phù hợp nhất.\"</p></div>
  <div style="display:flex;flex-direction:column;gap:10px;flex-shrink:0;">
    <a href="{bat_dau_href}" class="btn btn-secondary">Tìm điểm bắt đầu →</a>
    <a href="{Z}" class="btn btn-ink-inv" target="_blank">Nhắn Zalo {P}</a>
  </div>
</div>
</div></section>'''

# ══ LỘ TRÌNH ĐIỀU TRỊ (HUB) ══════════════════════════════
@register("dv_lo_trinh")
def c(from_file):
    c1_href = rel_path(from_file, "dv_c1")
    c2_href = rel_path(from_file, "dv_c2")
    c3_href = rel_path(from_file, "dv_c3")
    d1_href = rel_path(from_file, "dv_d1")
    m1_href = rel_path(from_file, "dv_m1")
    bat_dau_href = rel_path(from_file, "dv_bat_dau")

    lo_trinhs = [
        (c1_href,"C1","Căn Bản","990k–1,49tr/tháng","Vấn đề khởi phát hoặc nhẹ đến vừa. Chưa cần theo dõi chặt.",
         ["1 buổi khám đầu đủ thời gian","Phác đồ cá nhân hóa","Dưỡng sinh cơ bản 4 trụ cột","1 lần follow-up chủ động/tháng","Kênh Zalo hỏi đáp trong tháng điều trị"],"Phù hợp để bắt đầu. Có thể nâng lên C2 sau tháng đầu.","btn-outline"),
        (c2_href,"C2","Tiêu Chuẩn","1,8tr–2,9tr/tháng","Vấn đề mạn tính, nhiều triệu chứng đan xen. Cần theo dõi chủ động.",
         ["1 buổi khám đầu sâu — không vội","Điều chỉnh phác đồ trong tháng nếu cơ thể phản ứng","Dưỡng sinh cá nhân hóa chi tiết","Tóm tắt ca bệnh sau buổi đầu","Nhiều mốc theo dõi 1:1 trực tiếp","Báo cáo tiến triển cuối tháng"],"Lộ trình cân bằng nhất giữa chuyên sâu và chi phí.","btn-primary"),
        (c3_href,"C3","Từ Xa","990k–1,8tr/tháng","Người ở tỉnh, Việt kiều hoặc bận không đến được. Điều kiện phù hợp.",
         ["Phân tích thể bệnh qua Zalo + ảnh lưỡi","Phác đồ và dưỡng sinh gửi về","Theo dõi qua Zalo trong tháng","Gửi thuốc theo địa chỉ"],"Cần đủ thông tin và ảnh lưỡi rõ. Một số ca cần trực tiếp.","btn-outline"),
        (d1_href,"D1","Chuyên Sâu","5tr–10tr/tháng","Nhiều vấn đề đan xen. Cần theo dõi rất chặt. Muốn đầu tư chuyên sâu.",
         ["Bác sĩ dành thời gian ưu tiên cao nhất","Số buổi khám nhiều hơn","Theo dõi sát giữa các buổi","Báo cáo tiến triển chi tiết"],"Dành cho người cần đồng hành chuyên sâu nhất.","btn-ghost"),
    ]

    cards_html = ""
    for href, code, name, price, suitable, includes, note, btn_cls in lo_trinhs:
        incl_html = "".join(f'<li style="display:flex;gap:8px;font-size:.79rem;color:var(--ink-3);margin-bottom:6px;"><span style="color:var(--sage);">✓</span>{item}</li>' for item in includes)
        cards_html += f'''<div class="card" style="display:flex;flex-direction:column;">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:var(--s3);">
    <div><div class="eyebrow eyebrow--red" style="margin-bottom:4px;">{code}</div><div class="card-title">{name}</div></div>
    <div style="text-align:right;"><div style="font-size:.95rem;font-weight:600;color:var(--ink);">{price}</div></div>
  </div>
  <p style="font-size:.8rem;color:var(--ink-4);margin-bottom:var(--s3);font-style:italic;">{suitable}</p>
  <ul style="list-style:none;margin-bottom:var(--s3);flex:1;">{incl_html}</ul>
  <div style="font-size:.75rem;color:var(--ink-4);font-style:italic;border-top:1px solid var(--cream-2);padding-top:10px;margin-bottom:var(--s3);">{note}</div>
  <a href="{href}" class="btn {btn_cls}" style="text-align:center;justify-content:center;font-size:.78rem;">Xem chi tiết →</a>
</div>'''

    return dv_hero("Thuốc đúng chưa đủ —", "cần lộ trình đúng",
        "Tại Tâm Đạo Y Quán, không có khái niệm \"gói\" hay \"khoá\". Mỗi người nhận lộ trình phù hợp với thể bệnh, mức độ và hoàn cảnh thực tế.") + \
    f'''<section class="section section--white"><div class="wrap">
<div class="callout sr" style="margin-bottom:var(--s6);">
  <p><strong>5 nguyên tắc không bao giờ thay đổi:</strong> Điều trị theo thể trạng không theo bệnh danh · Không dùng thuốc khi chưa thật sự cần · Không điều trị vượt quá ngưỡng cơ thể · Không dừng khi triệu chứng vừa mới giảm · Mục tiêu là phục hồi nền tảng — không chỉ cắt triệu chứng.</p>
</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:var(--s4);align-items:start;" class="sr d1">{cards_html}</div>
<div style="background:var(--pale);border:1px solid var(--cream-2);border-radius:var(--r-xl);padding:var(--s5);margin-top:var(--s6);" class="sr d2">
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s5);">
    <div>
      <div class="eyebrow" style="margin-bottom:var(--s3);">4 giai đoạn điều trị tại Tâm Đạo</div>
      {''.join(f'<div style="display:flex;gap:var(--s3);align-items:center;margin-bottom:10px;"><div style="width:36px;height:36px;border-radius:50%;background:var(--ink);color:var(--cream);font-family:var(--f-serif);display:flex;align-items:center;justify-content:center;font-size:.85rem;flex-shrink:0;">{n}</div><div><div style="font-size:.85rem;font-weight:500;color:var(--ink);">{t} <span style="font-family:var(--f-serif);font-size:.75rem;color:var(--ink-4);">{zh}</span></div><p style="font-size:.77rem;color:var(--ink-4);">{d}</p></div></div>'
            for n, t, zh, d in [
                ("1","Khởi Nguyên","探本溯源","Tứ chẩn, biện chứng, xác định thể bệnh. Có thể cải thiện chỉ bằng dưỡng sinh."),
                ("2","An Căn","安根固本","Ổn định nền, thanh lọc. Chuẩn bị cho điều trị gốc. ~2–4 tuần."),
                ("3","Phục Gốc","復根治本","Điều trị gốc rễ tạng phủ. Giai đoạn thấy thay đổi rõ nhất. ~1–3 tháng."),
                ("4","Hồi Nguyên","回歸自然","Củng cố, xây dưỡng sinh lâu dài, phòng tái phát."),
            ])}
    </div>
    <div>
      <div class="eyebrow" style="margin-bottom:var(--s3);">Dưỡng sinh — phần không thể tách rời</div>
      <p style="font-size:.84rem;color:var(--ink-3);margin-bottom:var(--s3);">Trong mỗi lộ trình, thuốc chỉ là một phần. Phần còn lại — và thường là phần quyết định sự bền vững — là những gì người bệnh làm mỗi ngày.</p>
      {''.join(f'<div style="display:flex;gap:8px;align-items:flex-start;margin-bottom:8px;"><span style="color:var(--gold);">▸</span><span style="font-size:.82rem;color:var(--ink-2);">{t}</span></div>'
            for t in ["Nhịp sinh hoạt theo thể trạng — giờ ngủ, giờ ăn theo nhịp sinh học Đông y",
                      "Thực dưỡng theo từng giai đoạn — chọn đúng thực phẩm phù hợp cơ chế",
                      "Cách thở và giữ khí — thực hành đơn giản hàng ngày hỗ trợ điều hòa khí huyết",
                      "Điều chỉnh cảm xúc — Can khí uất kết là nguyên nhân nhiều bệnh"])}
    </div>
  </div>
</div>
<div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
  <a href="{bat_dau_href}" class="btn btn-secondary">Chưa biết chọn lộ trình nào? →</a>
  <a href="{m1_href}" class="btn btn-ghost">Gói duy trì hàng tháng →</a>
  <a href="{Z}" class="btn btn-ghost" target="_blank">Nhắn Zalo tư vấn trước</a>
</div>
</div></section>'''

# ══ C1: CĂN BẢN ══════════════════════════════════════════
@register("dv_c1")
def c(from_file):
    c2_href = rel_path(from_file, "dv_c2")
    bat_dau_href = rel_path(from_file, "dv_bat_dau")
    includes = [
        ("1 buổi khám đầu đủ thời gian","45–60 phút tứ chẩn, biện chứng, giải thích cơ chế, xây phác đồ"),
        ("Phác đồ thuốc cá nhân hóa","Thuốc thang hoặc bột tinh chế theo thể bệnh riêng — không đơn mẫu"),
        ("Dưỡng sinh cơ bản","4 trụ cột Ăn–Ngủ–Vận động–Cảm xúc theo thể bệnh"),
        ("1 lần follow-up chủ động/tháng","Đội ngũ hỏi thăm tiến triển — không để người bệnh tự xử lý"),
        ("Kênh Zalo hỏi đáp","Hỏi nhanh trong tháng điều trị — không cần chờ lịch tái khám"),
    ]
    suitable_yes = ["Vấn đề khởi phát hoặc mức nhẹ đến vừa: mất ngủ nhẹ, mệt mỏi vừa, tiêu hóa kém",
                    "Kinh nguyệt thất thường mức chưa phức tạp",
                    "Muốn bắt đầu điều trị YHCT nhưng chưa chắc về cam kết dài",
                    "Có thể tự thực hiện dưỡng sinh với hướng dẫn cơ bản"]
    suitable_no = ["Vấn đề mạn tính phức tạp cần theo dõi chặt — nên cân nhắc C2",
                   "Nhiều vấn đề đan xen cùng lúc",
                   "Cần điều chỉnh phác đồ nhiều lần trong tháng"]
    incl_html = "".join(f'<div style="padding:var(--s3) 0;border-bottom:1px solid var(--cream-2);"><div style="font-size:.85rem;font-weight:500;color:var(--ink);margin-bottom:4px;">{t}</div><p style="font-size:.79rem;color:var(--ink-4);">{d}</p></div>' for t, d in includes)
    return dv_hero("Lộ trình Căn Bản C1 —", "bước vào điều trị đúng cách",
        "990k–1,49tr/tháng · Dành cho vấn đề khởi phát hoặc mức độ nhẹ đến vừa.", light=True) + \
    f'''<section class="section section--white"><div class="wrap">
<div style="display:grid;grid-template-columns:1fr 340px;gap:var(--s8);align-items:start;">
  <div>
    <div class="eyebrow sr" style="margin-bottom:var(--s3);">Lộ trình C1 bao gồm</div>
    <div style="border:1px solid var(--cream-2);border-radius:var(--r-lg);overflow:hidden;" class="sr d1">{incl_html}</div>
    <div style="margin-top:var(--s5);" class="sr d2">
      {pros_cons(suitable_yes, suitable_no, "Phù hợp khi", "Cân nhắc lên C2 khi")}
    </div>
    <div class="callout" style="margin-top:var(--s4);" ><p>Sau tháng đầu, nếu cần theo dõi chặt hơn, có thể chuyển sang C2 dễ dàng — không phải bắt đầu lại từ đầu.</p></div>
    <div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
      <a href="{Z}" class="btn btn-secondary" target="_blank">Đặt lịch C1 qua Zalo →</a>
      <a href="{c2_href}" class="btn btn-ghost">Xem lộ trình C2 →</a>
      <a href="{bat_dau_href}" class="btn btn-ghost">Chưa biết nên chọn gì? →</a>
    </div>
  </div>
  <div class="sr d2">
    <div class="card" style="background:var(--ink);">
      <div style="font-size:.72rem;color:rgba(184,135,42,.6);font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px;">Chi phí tham khảo</div>
      <div style="font-family:var(--f-serif);font-size:1.4rem;color:var(--cream);margin-bottom:4px;">990k – 1,49tr</div>
      <p style="font-size:.75rem;color:rgba(239,231,212,.45);margin-bottom:var(--s4);">mỗi tháng · tùy thể bệnh và số buổi</p>
      <p style="font-size:.78rem;color:rgba(239,231,212,.5);margin-bottom:var(--s3);">Bao gồm: thuốc tháng đầu, buổi khám, dưỡng sinh, follow-up, kênh Zalo hỏi đáp.</p>
      <a href="{Z}" class="btn btn-ink-inv" style="width:100%;justify-content:center;font-size:.78rem;" target="_blank">Nhắn Zalo tư vấn trước</a>
    </div>
    <div class="callout callout--sage" style="margin-top:var(--s4);">
      <p style="font-size:.8rem;"><strong>Lưu ý:</strong> Chi phí chính xác được xác định sau buổi khám đầu — phụ thuộc vào thể bệnh, loại thuốc và số buổi trị liệu cần thiết. Con số trên là tham khảo phổ biến nhất.</p>
    </div>
  </div>
</div>
</div></section>'''

# ══ C2: TIÊU CHUẨN ═══════════════════════════════════════
@register("dv_c2")
def c(from_file):
    c1_href = rel_path(from_file, "dv_c1")
    c3_href = rel_path(from_file, "dv_c3")
    bat_dau_href = rel_path(from_file, "dv_bat_dau")
    includes = [
        ("1 buổi khám đầu sâu","Thời gian đủ dài — không vội, không ngắt"),
        ("Điều chỉnh phác đồ trong tháng","Nếu cơ thể phản ứng khác — bác sĩ điều chỉnh ngay, không chờ tái khám"),
        ("Dưỡng sinh cá nhân hóa chi tiết","Cụ thể theo thể bệnh, từng giai đoạn và mùa"),
        ("Tóm tắt ca bệnh sau buổi đầu","Văn bản rõ ràng — người bệnh biết mình đang ở đâu"),
        ("Nhiều mốc theo dõi 1:1 trực tiếp","Bác sĩ trực tiếp theo dõi — không chỉ CSKH"),
        ("Báo cáo tiến triển cuối tháng","Người bệnh biết cơ thể đang thay đổi thế nào"),
    ]
    suitable_yes = ["Mất ngủ kéo dài / stress – lo âu nhẹ đến vừa","Tiêu hóa mạn tính, đã điều trị nhiều nơi chưa bền","Nhiều vấn đề đan xen cùng lúc","Phụ nữ trung niên nội tiết không ổn","Cần theo dõi chặt hơn mức C1"]
    incl_html = "".join(f'<div style="padding:var(--s3) 0;border-bottom:1px solid var(--cream-2);"><div style="font-size:.85rem;font-weight:500;color:var(--ink);margin-bottom:4px;">{t}</div><p style="font-size:.79rem;color:var(--ink-4);">{d}</p></div>' for t, d in includes)
    return dv_hero("Lộ trình Tiêu Chuẩn C2 —", "điều trị chuyên sâu với theo dõi chủ động",
        "1,8tr–2,9tr/tháng · Lộ trình cân bằng nhất giữa chuyên sâu và chi phí.", light=True) + \
    f'''<section class="section section--white"><div class="wrap">
<div style="display:grid;grid-template-columns:1fr 340px;gap:var(--s8);align-items:start;">
  <div>
    <div class="eyebrow sr" style="margin-bottom:var(--s3);">Lộ trình C2 bao gồm</div>
    <div style="border:1px solid var(--cream-2);border-radius:var(--r-lg);overflow:hidden;" class="sr d1">{incl_html}</div>
    <div style="margin-top:var(--s5);" class="sr d2">
      <div class="eyebrow" style="margin-bottom:var(--s3);">Phù hợp với ai</div>
      <div style="display:flex;flex-direction:column;gap:6px;">
        {''.join(f'<div style="display:flex;gap:8px;align-items:flex-start;"><span style="color:var(--sage);">✓</span><span style="font-size:.84rem;color:var(--ink-2);">{t}</span></div>' for t in suitable_yes)}
      </div>
    </div>
    <div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
      <a href="{Z}" class="btn btn-secondary" target="_blank">Đặt lịch C2 qua Zalo →</a>
      <a href="{c1_href}" class="btn btn-ghost">Xem lộ trình C1 →</a>
      <a href="{c3_href}" class="btn btn-ghost">Xem C3 (Từ xa) →</a>
    </div>
  </div>
  <div class="sr d2">
    <div class="card" style="background:var(--ink);">
      <div style="font-size:.72rem;color:rgba(184,135,42,.6);font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px;">Chi phí tham khảo</div>
      <div style="font-family:var(--f-serif);font-size:1.4rem;color:var(--cream);margin-bottom:4px;">1,8tr – 2,9tr</div>
      <p style="font-size:.75rem;color:rgba(239,231,212,.45);margin-bottom:var(--s4);">mỗi tháng · tùy thể bệnh và số buổi</p>
      <a href="{Z}" class="btn btn-ink-inv" style="width:100%;justify-content:center;font-size:.78rem;" target="_blank">Nhắn Zalo tư vấn trước</a>
    </div>
    <div class="card" style="margin-top:var(--s4);">
      <div class="eyebrow" style="margin-bottom:var(--s3);">C2 khác C1 ở điểm nào?</div>
      {''.join(f'<div style="display:flex;gap:8px;align-items:flex-start;margin-bottom:8px;"><span style="color:var(--red-mid);">→</span><span style="font-size:.8rem;color:var(--ink-3);">{t}</span></div>'
            for t in ["Nhiều mốc theo dõi hơn — bác sĩ trực tiếp, không chỉ CSKH","Điều chỉnh phác đồ trong tháng nếu cần — không chờ tái khám","Tóm tắt ca bệnh bằng văn bản sau buổi đầu","Báo cáo tiến triển cuối tháng"])}
    </div>
    <a href="{bat_dau_href}" class="btn btn-ghost" style="margin-top:var(--s3);display:block;text-align:center;">Chưa biết chọn C1 hay C2? →</a>
  </div>
</div>
</div></section>'''

# ══ C3: TỪ XA ════════════════════════════════════════════
@register("dv_c3")
def c(from_file):
    c1_href = rel_path(from_file, "dv_c1")
    ht_o_xa_href = rel_path(from_file, "ht_o_xa")
    includes = [
        ("Phân tích thể bệnh qua Zalo + ảnh lưỡi","Mô tả chi tiết và ảnh lưỡi buổi sáng — Thu Phong phân tích và trao đổi"),
        ("Phác đồ cá nhân hóa gửi qua Zalo","Phác đồ văn bản rõ ràng, giải thích cơ chế, hướng dẫn từng phần"),
        ("Dưỡng sinh cá nhân hóa từ xa","4 trụ cột theo thể bệnh — thực hành được tại nhà"),
        ("Gửi thuốc về địa chỉ","Thuốc thang hoặc bột tinh chế gửi theo đơn tháng"),
        ("Theo dõi qua Zalo trong tháng","Hỏi đáp và theo dõi tiến triển — không cần đến trực tiếp"),
    ]
    dk_can = ["Vấn đề mạn tính ổn định — không cấp cứu, không cần can thiệp tay","Có thể mô tả chi tiết triệu chứng bằng văn bản và ảnh","Chụp được ảnh lưỡi rõ nét (hướng dẫn sẽ được gửi)","Có địa chỉ nhận thuốc cố định"]
    dk_khong = ["Cần châm cứu, xoa bóp hoặc trị liệu tay trực tiếp","Vấn đề phức tạp, cần khám thực thể trực tiếp","Lần đầu điều trị với vấn đề chưa rõ ràng — nên khám trực tiếp lần đầu"]
    incl_html = "".join(f'<div style="padding:var(--s3) 0;border-bottom:1px solid var(--cream-2);"><div style="font-size:.85rem;font-weight:500;color:var(--ink);margin-bottom:4px;">{t}</div><p style="font-size:.79rem;color:var(--ink-4);">{d}</p></div>' for t, d in includes)
    return dv_hero("Lộ trình Từ Xa C3 —", "hỗ trợ YHCT không cần đến trực tiếp",
        "990k–1,8tr/tháng · Dành cho người ở tỉnh, Việt kiều hoặc bận không đến được.", light=True) + \
    f'''<section class="section section--white"><div class="wrap">
<div style="display:grid;grid-template-columns:1fr 340px;gap:var(--s8);align-items:start;">
  <div>
    <div class="eyebrow sr" style="margin-bottom:var(--s3);">Lộ trình C3 bao gồm</div>
    <div style="border:1px solid var(--cream-2);border-radius:var(--r-lg);overflow:hidden;" class="sr d1">{incl_html}</div>
    <div style="margin-top:var(--s5);" class="sr d2">
      {pros_cons(dk_can, dk_khong, "Điều kiện cần", "Khi cần đến trực tiếp")}
    </div>
    <div class="callout" style="margin-top:var(--s4);" ><p><strong>Cách chụp ảnh lưỡi đúng:</strong> Ánh sáng tự nhiên hoặc đèn trắng, buổi sáng trước khi ăn uống, thè lưỡi tự nhiên không căng, ảnh rõ nét thấy toàn bộ mặt lưỡi và rìa. Hướng dẫn chi tiết sẽ được gửi khi bắt đầu.</p></div>
    <div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
      <a href="{Z}" class="btn btn-secondary" target="_blank">Nhắn Zalo đặt lịch C3 →</a>
      <a href="{ht_o_xa_href}" class="btn btn-ghost">Hướng dẫn hỗ trợ từ xa →</a>
      <a href="{c1_href}" class="btn btn-ghost">Xem C1 nếu ở Hà Nội →</a>
    </div>
  </div>
  <div class="sr d2">
    <div class="card" style="background:var(--ink);">
      <div style="font-size:.72rem;color:rgba(184,135,42,.6);font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px;">Chi phí tham khảo</div>
      <div style="font-family:var(--f-serif);font-size:1.4rem;color:var(--cream);margin-bottom:4px;">990k – 1,8tr</div>
      <p style="font-size:.75rem;color:rgba(239,231,212,.45);margin-bottom:4px;">mỗi tháng · tùy thể bệnh</p>
      <p style="font-size:.73rem;color:rgba(239,231,212,.35);margin-bottom:var(--s4);">(Chưa bao gồm phí vận chuyển thuốc)</p>
      <a href="{Z}" class="btn btn-ink-inv" style="width:100%;justify-content:center;font-size:.78rem;" target="_blank">Nhắn Zalo tư vấn</a>
    </div>
  </div>
</div>
</div></section>'''

# ══ D1: CHUYÊN SÂU ═══════════════════════════════════════
@register("dv_d1")
def c(from_file):
    c2_href = rel_path(from_file, "dv_c2")
    return dv_hero("Đồng Hành Chuyên Sâu D1 —", "điều trị mạn tính với theo dõi ưu tiên cao nhất",
        "5tr–10tr/tháng · Dành cho người cần đồng hành chuyên sâu nhất.", light=True) + \
    f'''<section class="section section--white"><div class="wrap-md">
<div class="callout callout--sage sr"><p><strong>D1 dành cho ai:</strong> Nhiều vấn đề đan xen phức tạp (nội tiết + giấc ngủ + tiêu hóa + stress). Bệnh mạn tính nặng cần theo dõi rất chặt. Người bận, thu nhập cao, muốn hệ thống chăm sức khỏe nghiêm túc.</p></div>
<div class="prose sr d1" style="margin-top:var(--s5);">
  <h3>D1 bao gồm</h3>
  <ul>
    <li>Bác sĩ dành thời gian ưu tiên cao nhất — không chia sẻ sự chú ý</li>
    <li>Số buổi khám và trị liệu nhiều hơn — theo mức độ cần thiết thực tế</li>
    <li>Tóm tắt ca bệnh chi tiết sau buổi đầu bằng văn bản</li>
    <li>Nhiều mốc theo dõi 1:1 — bác sĩ trực tiếp theo dõi, không qua trung gian</li>
    <li>Báo cáo tiến triển chi tiết cuối mỗi tháng</li>
    <li>Điều chỉnh phác đồ linh hoạt theo tiến triển thực tế</li>
  </ul>
</div>
<div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d2">
  <a href="{Z}" class="btn btn-secondary" target="_blank">Trao đổi về D1 qua Zalo →</a>
  <a href="{c2_href}" class="btn btn-ghost">Xem lộ trình C2 →</a>
</div>
</div></section>'''

# ══ M1: DUY TRÌ ══════════════════════════════════════════
@register("dv_m1")
def c(from_file):
    wellness_href = rel_path(from_file, "dv_wellness")
    c1_href = rel_path(from_file, "dv_c1")
    return dv_hero("Gói Duy Trì Hàng Tháng E1/M1 —", "giữ kết quả điều trị bền vững",
        "Dành cho người đã hoàn thành lộ trình điều trị và muốn duy trì kết quả dài hạn.", light=True) + \
    f'''<section class="section section--white"><div class="wrap-md">
<div class="prose sr d1">
  <p>Sau khi hoàn thành lộ trình điều trị chính (C1/C2), cơ thể đã ổn định nhưng vẫn cần được nuôi dưỡng đúng cách để giữ kết quả. Gói M1 là bước chuyển tự nhiên sang duy trì dài hạn.</p>
  <h3>Gói M1 bao gồm</h3>
  <ul>
    <li>Tip dưỡng sinh theo mùa, theo thể trạng đã xác định</li>
    <li>Checklist tự theo dõi hàng tháng</li>
    <li>1 lần hỏi thăm chủ động từ đội ngũ</li>
    <li>Ưu tiên đăng ký workshop và sự kiện của Tâm Đạo</li>
    <li>Tài liệu ăn uống / ngủ / vận động cập nhật theo mùa</li>
  </ul>
</div>
<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:var(--s5);" class="sr d2">
  <a href="{wellness_href}" class="btn btn-secondary">Xem Wellness Circle →</a>
  <a href="{c1_href}" class="btn btn-ghost">Bắt đầu từ lộ trình C1 →</a>
</div>
</div></section>'''

# ══ TRỊ LIỆU KHÔNG DÙNG THUỐC ════════════════════════════
@register("dv_tri_lieu")
def c(from_file):
    lo_trinh_href = rel_path(from_file, "dv_lo_trinh")
    methods = [
        ("🔮","Châm cứu","Hỗ trợ cải thiện đau nhức, rối loạn giấc ngủ, căng thẳng mạn, mệt mỏi sâu. Thông kinh lạc, hỗ trợ tạng phủ, giảm ứ trệ.","250–350k/buổi"),
        ("🌿","Cứu ngải (Moxibustion)","Nhiệt từ ngải cứu kích thích huyệt vị — đặc biệt hiệu quả với tình trạng hàn, dương hư, đau lạnh, mệt sâu.","250–350k/buổi"),
        ("🤲","Xoa bóp bấm huyệt","Thư giãn cơ, thông khí huyết, hỗ trợ tạng phủ. Kết hợp với châm cứu cho hiệu quả tốt hơn.","350–500k/buổi"),
        ("🫧","Giác hơi","Thông lưu thông khí huyết cục bộ, giảm đau nhức, thư giãn cơ. Phù hợp với đau vai gáy, đau lưng mạn tính.","250–350k/buổi"),
    ]
    cards = "".join(f'<div class="card"><div class="card-icon">{icon}</div><div class="card-title">{t}</div><p class="card-desc">{d}</p><div class="eyebrow" style="margin-top:var(--s3);">{price}</div></div>' for icon, t, d, price in methods)
    return dv_hero("Đôi khi cơ thể không cần thêm thuốc —", "cần được thông lại khí huyết",
        "Trị liệu không dùng thuốc tại Tâm Đạo là bước đệm an toàn, nhẹ nhàng và hiệu quả — phù hợp với nhiều vấn đề sức khỏe phổ biến.", light=True) + \
    f'''<section class="section section--white"><div class="wrap">
<div class="hub-grid hub-grid--4 sr d1">{cards}</div>
<div style="background:var(--pale);border:1px solid var(--cream-2);border-radius:var(--r-xl);padding:var(--s5);margin-top:var(--s6);" class="sr d2">
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s5);">
    <div>
      <div class="eyebrow" style="margin-bottom:var(--s3);">Phù hợp với</div>
      {''.join(f'<div style="display:flex;gap:8px;align-items:flex-start;margin-bottom:8px;"><span style="color:var(--sage);">✓</span><span style="font-size:.83rem;color:var(--ink-2);">{t}</span></div>'
            for t in ["Đau nhức cơ xương khớp mạn tính","Mất ngủ, căng thẳng mạn, stress","Mệt mỏi sâu, năng lượng suy giảm","Người muốn thử YHCT nhẹ nhàng trước","Dùng song song với lộ trình thuốc để tăng hiệu quả"])}
    </div>
    <div>
      <div class="eyebrow" style="margin-bottom:var(--s3);">Đơn lẻ hay kết hợp?</div>
      <p style="font-size:.84rem;color:var(--ink-3);">Trị liệu có thể dùng độc lập hoặc kết hợp với lộ trình thuốc trong C1/C2. Khi kết hợp, hiệu quả thường rõ hơn và thời gian phục hồi ngắn hơn. Thu Phong sẽ gợi ý phối hợp phù hợp sau buổi biện chứng đầu.</p>
    </div>
  </div>
</div>
<div style="margin-top:var(--s4);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
  <a href="{Z}" class="btn btn-secondary" target="_blank">Đặt lịch trị liệu qua Zalo →</a>
  <a href="{lo_trinh_href}" class="btn btn-ghost">Xem kết hợp với lộ trình →</a>
</div>
</div></section>'''

# ══ DƯỠNG SINH CÁ NHÂN HÓA ═══════════════════════════════
@register("dv_duong_sinh")
def c(from_file):
    b2_href = rel_path(from_file, "dv_b2")
    cn_ds_href = rel_path(from_file, "cn_duong_sinh")
    pillars = [
        ("🍚","Ăn uống","Không kiêng khem khắt khe — chọn đúng thực phẩm phù hợp cơ chế thể bệnh đang điều trị. Thực dưỡng theo từng giai đoạn và mùa."),
        ("🌙","Sinh hoạt & Giấc ngủ","Giờ ngủ, giờ ăn, thời điểm nghỉ ngơi theo nhịp sinh học Đông y. 12 giờ tạng phủ — sống đúng nhịp tự nhiên."),
        ("🧘","Vận động nhẹ","Không phải ai cũng cần tập nặng. Vận động đúng thể bệnh: đi bộ sáng sớm, khí công nhẹ, bài thở — theo từng thể trạng."),
        ("💭","Điều hòa cảm xúc","Can khí uất kết là nguyên nhân nhiều bệnh — không có thuốc nào chữa được nếu nguồn gốc cảm xúc không được xử lý."),
    ]
    cards = "".join(f'<div class="card card--cream"><div style="font-size:1.8rem;margin-bottom:var(--s3);">{icon}</div><div class="card-title">{t}</div><p class="card-desc">{d}</p></div>' for icon, t, d in pillars)
    return dv_hero("Dưỡng sinh không đợi đến lúc thành bệnh —", "4 trụ cột theo thể trạng",
        "Dưỡng sinh trong YHCT không phải là tập thể dục hay ăn kiêng. Đó là cách điều chỉnh 4 trụ cột cơ bản — theo thể bệnh riêng của từng người, từng giai đoạn, từng mùa.", light=True) + \
    f'''<section class="section section--white"><div class="wrap">
<div class="hub-grid hub-grid--4 sr d1">{cards}</div>
<div style="display:grid;grid-template-columns:1fr 320px;gap:var(--s8);align-items:start;margin-top:var(--s6);">
  <div class="sr d2">
    <div class="eyebrow" style="margin-bottom:var(--s3);">Tại sao dưỡng sinh phải cá nhân hóa?</div>
    <div class="prose">
      <p>Người có Thận dương hư cần ăn ấm, tránh lạnh — ngược với người có âm hư nội nhiệt. Người Tỳ Vị hư cần ăn sáng đúng giờ, tránh đồ lạnh sống — khác với người Can hỏa vượng. Không có một bộ dưỡng sinh đúng cho tất cả mọi người.</p>
      <p>Dưỡng sinh tại Tâm Đạo được xây sau buổi khám biện chứng — dựa trên thể bệnh thực tế, không phải lý thuyết chung.</p>
    </div>
    <div style="margin-top:var(--s4);"><a href="{cn_ds_href}" class="btn btn-ghost">Đọc về dưỡng sinh 4 trụ cột →</a></div>
  </div>
  <div class="sr d2">
    <div class="card" style="background:var(--ink);">
      <div class="eyebrow eyebrow--pale" style="margin-bottom:var(--s3);">Gói Khởi đầu 7 ngày</div>
      <div style="font-family:var(--f-serif);font-size:1.1rem;color:var(--cream);margin-bottom:8px;">Bắt đầu nhỏ nhất — không cần khám ngay</div>
      <p style="font-size:.79rem;color:rgba(239,231,212,.55);margin-bottom:var(--s3);">Bộ dưỡng sinh 7 ngày đầu theo thể trạng cơ bản. Phù hợp người chưa sẵn sàng khám ngay.</p>
      <a href="{b2_href}" class="btn btn-ink-inv" style="width:100%;justify-content:center;font-size:.78rem;">Xem Gói 7 ngày →</a>
    </div>
    <div class="card" style="margin-top:var(--s4);">
      <div class="eyebrow" style="margin-bottom:var(--s3);">Dưỡng sinh trong lộ trình điều trị</div>
      <p style="font-size:.81rem;color:var(--ink-3);">Mọi lộ trình C1/C2/C3 đều đi kèm dưỡng sinh cá nhân hóa. Đây là một nửa của phác đồ — không phải lời dặn thêm.</p>
    </div>
  </div>
</div>
</div></section>'''

# ══ GÓI KHỞI ĐẦU 7 NGÀY ═════════════════════════════════
@register("dv_b2")
def c(from_file):
    ds_href = rel_path(from_file, "dv_duong_sinh")
    cn_tai_ve_href = rel_path(from_file, "cn_tai_ve")
    c1_href = rel_path(from_file, "dv_c1")
    return dv_hero("Gói Khởi Đầu Dưỡng Sinh 7 Ngày —", "bước vào nhỏ nhất không cần khám ngay",
        "299–490k · Dành cho người muốn bắt đầu dưỡng sinh trước khi khám chính thức.", light=True) + \
    f'''<section class="section section--white"><div class="wrap-md">
<div class="callout callout--sage sr"><p><strong>Gói này phù hợp với ai:</strong> Chưa sẵn sàng khám ngay nhưng muốn bắt đầu làm gì đó. Đang tự cảm thấy cơ thể không ổn nhưng chưa có triệu chứng rõ. Muốn thử dưỡng sinh trước khi cam kết lộ trình dài.</p></div>
<div class="prose sr d1" style="margin-top:var(--s5);">
  <h3>Gói 7 ngày bao gồm</h3>
  <ul>
    <li>Bảng câu hỏi tự soi thể trạng cơ bản (15 câu) — xác định hướng dưỡng sinh phù hợp</li>
    <li>Bộ dưỡng sinh 7 ngày theo thể trạng cơ bản: ăn gì, ngủ lúc nào, vận động ra sao, bài thở đơn giản</li>
    <li>Hướng dẫn chụp ảnh lưỡi và đọc cơ bản — biết cơ thể đang nói gì</li>
    <li>Checklist tự theo dõi hàng ngày — biết đang đi đúng hướng không</li>
    <li>1 lần hỏi đáp với đội ngũ qua Zalo sau 7 ngày</li>
  </ul>
  <h3>Sau 7 ngày</h3>
  <p>Nếu cảm thấy tốt và muốn tiếp tục, có thể đặt lịch khám để xây lộ trình dài hạn. Nếu chưa cần — dưỡng sinh đúng cách vẫn mang lại giá trị thực sự.</p>
</div>
<div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d2">
  <a href="{Z}" class="btn btn-secondary" target="_blank">Đặt gói 7 ngày qua Zalo →</a>
  <a href="{cn_tai_ve_href}" class="btn btn-ghost">Xem cẩm nang miễn phí →</a>
  <a href="{c1_href}" class="btn btn-ghost">Xem lộ trình C1 →</a>
</div>
</div></section>'''

# ══ TÌM THEO VẤN ĐỀ ══════════════════════════════════════
@register("dv_theo_van_de")
def c(from_file):
    vds = [
        ("dv_mat_ngu","🌙","Mất ngủ – Khó ngủ","Khó vào giấc, hay tỉnh đêm, ngủ không sâu, sáng mệt dù ngủ đủ giờ."),
        ("dv_met_moi","⚡","Mệt mỏi – Khí huyết kém","Mệt dù ngủ đủ, uể oải, hay chóng mặt, tay chân lạnh, xanh xao."),
        ("dv_tieu_hoa","🫁","Tiêu hóa kém – Đầy bụng","Ăn ít vẫn đầy, chậm tiêu, ợ hơi, phân lỏng hoặc táo bón xen kẽ."),
        ("dv_stress","🧠","Căng thẳng – Lo âu – Stress","Hay cáu gắt, lo âu vô cớ, tim đập nhanh, khó tập trung, ngực tức."),
        ("dv_phu_nu","🌸","Phụ nữ trung niên kiệt sức","Bốc hỏa, đổ mồ hôi đêm, kinh nguyệt thay đổi, mệt không lý do."),
        ("dv_dau_nhuc","🦴","Đau nhức cơ xương khớp","Đau vai gáy, đau lưng, đau gối, đau nhức do thời tiết, tái đi tái lại."),
    ]
    cards = "".join(f'<a href="{rel_path(from_file,k)}" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.8rem;margin-bottom:var(--s3);">{icon}</div><div class="card-title">{t}</div><p class="card-desc">{d}</p><div class="card-link">Xem hỗ trợ →</div></a>' for k,icon,t,d in vds)
    bat_dau_href = rel_path(from_file, "dv_bat_dau")
    return dv_hero("Bạn không cần biết tên bệnh —", "chỉ cần biết mình đang gặp gì",
        "Chọn vấn đề gần nhất với những gì bạn đang trải qua — chúng tôi sẽ giải thích cơ chế và gợi ý dịch vụ phù hợp.", light=True) + \
    f'''<section class="section section--white"><div class="wrap">
<div class="hub-grid sr d1">{cards}</div>
<div style="text-align:center;margin-top:var(--s6);" class="sr d2">
  <p style="font-size:.9rem;color:var(--ink-3);margin-bottom:var(--s3);">Không thấy vấn đề của mình trong danh sách trên? Nhắn Zalo mô tả — đội ngũ sẽ giúp phân luồng.</p>
  <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;">
    <a href="{bat_dau_href}" class="btn btn-secondary">Tìm điểm bắt đầu phù hợp →</a>
    <a href="{Z}" class="btn btn-ghost" target="_blank">Nhắn Zalo mô tả tình trạng</a>
  </div>
</div>
</div></section>'''

# ══ 6 TRANG DỊCH VỤ THEO VẤN ĐỀ ════════════════════════

def van_de_page(page_key, from_file, title_h1, title_em, hero_sub, mechanism, symptoms, suitable, service_keys):
    """Template chung cho 6 trang dịch vụ theo vấn đề"""
    bl_map = {"dv_mat_ngu":"bl_mat_ngu","dv_met_moi":"bl_met_moi","dv_tieu_hoa":"bl_tieu_hoa",
              "dv_stress":"bl_stress","dv_phu_nu":"bl_phu_nu","dv_dau_nhuc":"bl_dau_nhuc"}
    bl_key = bl_map.get(page_key)
    bl_href = rel_path(from_file, bl_key) if bl_key else "#"

    sv_html = ""
    for key, label in service_keys:
        sv_href = rel_path(from_file, key)
        sv_title = PAGES[key]["title"].split(" – ")[0].split(" |")[0]
        sv_html += f'<a href="{sv_href}" class="btn btn-outline" style="font-size:.78rem;">{label} →</a>'

    symp_html = "".join(f'<div style="display:flex;gap:8px;align-items:flex-start;margin-bottom:8px;"><span style="color:var(--red-mid);">·</span><span style="font-size:.84rem;color:var(--ink-2);">{s}</span></div>' for s in symptoms)
    suited_html = "".join(f'<div style="display:flex;gap:8px;align-items:flex-start;margin-bottom:8px;"><span style="color:var(--sage);">✓</span><span style="font-size:.84rem;color:var(--ink-2);">{s}</span></div>' for s in suitable)

    return build_hero(title_h1, title_em, hero_sub, eyebrow="Dịch vụ · Theo vấn đề", dark=True) + \
    f'''<section class="section section--white"><div class="wrap">
<div style="display:grid;grid-template-columns:1fr 320px;gap:var(--s8);align-items:start;">
  <div>
    <div class="eyebrow sr">YHCT nhìn vấn đề này như thế nào</div>
    <h2 class="section-title sr d1" style="margin:var(--s2) 0 var(--s4);">Cơ chế và điều trị</h2>
    <div class="prose sr d2"><p>{mechanism}</p></div>
    <div style="margin-top:var(--s5);" class="sr d2">
      <div class="eyebrow" style="margin-bottom:var(--s3);">Bạn có đang gặp</div>
      {symp_html}
    </div>
    <div style="margin-top:var(--s5);" class="sr d3">
      <div class="eyebrow" style="margin-bottom:var(--s3);">Điều trị tại Tâm Đạo phù hợp khi</div>
      {suited_html}
    </div>
    <div class="callout" style="margin-top:var(--s4);" ><p>Các thông tin trên mang tính tham khảo. Thể bệnh cụ thể cần được biện chứng trực tiếp để xác định phác đồ đúng.</p></div>
    <div style="margin-top:var(--s5);"><a href="{bl_href}" class="btn btn-ghost">Đọc thêm về bệnh lý này →</a></div>
  </div>
  <div class="sr d2">
    <div class="card" style="margin-bottom:var(--s4);background:var(--ink);">
      <div class="eyebrow eyebrow--pale" style="margin-bottom:var(--s3);">Bắt đầu từ đây</div>
      <p style="font-size:.82rem;color:rgba(239,231,212,.6);margin-bottom:var(--s3);">Nhắn Zalo mô tả ngắn tình trạng — đội ngũ định hướng dịch vụ phù hợp không áp lực.</p>
      <a href="{Z}" class="btn btn-ink-inv" style="width:100%;justify-content:center;font-size:.78rem;" target="_blank">Nhắn Zalo {P} →</a>
    </div>
    <div class="card">
      <div class="eyebrow" style="margin-bottom:var(--s3);">Dịch vụ liên quan</div>
      <div style="display:flex;flex-direction:column;gap:8px;">{sv_html}</div>
    </div>
  </div>
</div>
</div></section>'''

@register("dv_mat_ngu")
def c(from_file):
    return van_de_page("dv_mat_ngu", from_file,
        "Mất ngủ, khó ngủ —", "điều trị từ gốc không phụ thuộc thuốc ngủ",
        "Theo YHCT, mất ngủ thường bắt nguồn từ Tâm Thận bất giao, Can khí uất kết hoặc Tỳ Vị mất điều hòa. Điều trị đúng căn nguyên — không phụ thuộc thuốc ngủ.",
        "Mất ngủ trong YHCT không phải chỉ là 'đầu óc quá nhiều chuyện'. Đây là biểu hiện của tạng phủ đang mất cân bằng. Can khí uất kết gây tỉnh lúc 1–3h sáng. Tâm Thận bất giao gây khó vào giấc. Tỳ Vị bất hòa gây ngủ không sâu. Mỗi thể cần phác đồ riêng.",
        ["Khó vào giấc — nằm xuống lại nghĩ nhiều","Hay tỉnh lúc 1–3h sáng, khó ngủ lại","Ngủ không sâu, hay mơ, sáng mệt dù ngủ đủ giờ","Hồi hộp, lo âu trước khi ngủ"],
        ["Mất ngủ kéo dài hơn 4–6 tuần","Không muốn phụ thuộc thuốc ngủ lâu dài","Đã điều trị Tây y chưa bền vững","Muốn hiểu cơ chế và điều trị từ gốc"],
        [("dv_c2","Lộ trình C2"),("dv_tri_lieu","Trị liệu châm cứu"),("dv_bat_dau","Bắt đầu từ đâu")])

@register("dv_met_moi")
def c(from_file):
    return van_de_page("dv_met_moi", from_file,
        "Mệt mỏi, khí huyết kém —", "phục hồi năng lượng từ nền tảng",
        "Khí huyết kém là trạng thái cơ thể thiếu năng lượng vận hành (Khí hư) và thiếu nền tảng nuôi dưỡng (Huyết hư). Không thể giải quyết bằng uống thêm cà phê hay thuốc bổ chung chung.",
        "Không phải vì bạn lười. Cơ thể đang thiếu nguồn lực thật sự. Khí hư: mệt sau gắng sức nhỏ, thở ngắn. Huyết hư: mặt nhợt, chóng mặt, hay quên. Dương hư: lạnh tay chân, người lạnh. Mỗi thể cần phác đồ khác nhau.",
        ["Mệt dù ngủ đủ giấc","Uể oải, không có sức sau các hoạt động nhỏ","Hay chóng mặt khi đứng lên","Tay chân lạnh dù thời tiết không quá lạnh","Da mặt nhợt nhạt, thường xuyên xanh xao"],
        ["Mệt mỏi kéo dài hơn 1–3 tháng","Đã kiểm tra Tây y không ra bệnh rõ","Muốn phục hồi năng lượng từ nền","Sẵn sàng điều chỉnh lối sống song song"],
        [("dv_c1","Lộ trình C1"),("dv_b2","Gói khởi đầu 7 ngày"),("dv_bat_dau","Bắt đầu từ đâu")])

@register("dv_tieu_hoa")
def c(from_file):
    return van_de_page("dv_tieu_hoa", from_file,
        "Tiêu hóa kém, đầy bụng —", "Tỳ Vị mất điều hòa và điều trị từ căn",
        "Tiêu hóa kém theo YHCT không phải đơn giản là 'dạ dày yếu'. Đó là Tỳ Vị mất khả năng vận hóa — thường do stress, ăn uống sai nhịp, hoặc thuốc kháng sinh kéo dài.",
        "Ăn ít mà vẫn đầy. Uống nhiều thuốc mà không bền. Tỳ Vị yếu gây đầy bụng, chậm tiêu, ợ hơi, phân lỏng. Điều trị cần kết hợp thuốc YHCT kiện Tỳ vận Vị với dưỡng sinh ăn uống đúng nhịp Tỳ.",
        ["Ăn ít vẫn đầy, nặng bụng sau ăn","Hay ợ hơi, ợ chua","Phân lỏng hoặc táo bón xen kẽ không đều","Buồn nôn nhẹ hoặc chán ăn kéo dài","Người mệt mỏi sau bữa ăn"],
        ["Tiêu hóa kém kéo dài hơn 1 tháng","Hay bị nặng lên khi stress","Muốn điều trị căn nguyên không chỉ cắt triệu chứng"],
        [("dv_c1","Lộ trình C1"),("dv_c2","Lộ trình C2"),("dv_bat_dau","Bắt đầu từ đâu")])

@register("dv_stress")
def c(from_file):
    return van_de_page("dv_stress", from_file,
        "Căng thẳng, lo âu, stress —", "Can khí uất kết và điều trị không dùng thuốc an thần",
        "Không phải bạn yếu đuối. Cơ thể đang mang quá nhiều mà không được giải tỏa. Theo YHCT, stress mạn tính làm Can khí uất kết — khí không lưu thông ảnh hưởng đến toàn bộ hệ thống tạng phủ.",
        "Can khí uất kết ảnh hưởng đến: Tâm (hồi hộp, tim đập nhanh), Tỳ (tiêu hóa kém khi stress), Phế (thở nông, ngực tức). Điều trị cần sơ Can lý khí, không chỉ dùng thuốc an thần làm mờ triệu chứng.",
        ["Hay cáu gắt, dễ bực bội dù không muốn","Lo âu không rõ lý do, khó ngủ","Ngực tức, hay thở dài, đôi khi hồi hộp","Tiêu hóa hay bị trục trặc khi stress tăng","Căng đầu, đau đầu hai bên"],
        ["Stress kéo dài hơn 2–3 tháng","Không muốn phụ thuộc thuốc an thần","Muốn điều trị từ gốc qua cơ chế tạng phủ"],
        [("dv_c2","Lộ trình C2"),("dv_tri_lieu","Châm cứu thư giãn"),("dv_bat_dau","Bắt đầu từ đâu")])

@register("dv_phu_nu")
def c(from_file):
    return van_de_page("dv_phu_nu", from_file,
        "Phụ nữ trung niên kiệt sức —", "điều trị toàn diện không chỉ bổ sung hormone",
        "Không phải vì bạn già đi. Cơ thể đang kiệt ở nhiều tầng cùng lúc. YHCT nhìn giai đoạn 35–55 tuổi ở phụ nữ như thời điểm Thận tinh và Thận âm bắt đầu suy giảm — kéo theo hàng loạt triệu chứng.",
        "Phụ nữ giai đoạn 35–55 thường phải đối mặt với: nội tiết dao động, gánh nặng gia đình + công việc, cảm xúc tích tụ lâu năm. YHCT không nhìn từng triệu chứng riêng lẻ — nhìn toàn bộ bức tranh Thận âm hư + Can khí uất + Tỳ Vị suy.",
        ["Bốc hỏa, đổ mồ hôi đêm","Mất ngủ hoặc ngủ không sâu","Kinh nguyệt không đều hoặc lượng thay đổi","Mệt mỏi không lý do, khó tập trung","Hay cáu gắt, tâm trạng thất thường"],
        ["Giai đoạn tiền mãn kinh 35–55 tuổi","Muốn tiếp cận toàn diện không chỉ hormone","Đã thử nhiều cách chưa bền vững"],
        [("dv_c2","Lộ trình C2"),("dv_d1","Đồng hành chuyên sâu D1"),("dv_bat_dau","Bắt đầu từ đâu")])

@register("dv_dau_nhuc")
def c(from_file):
    return van_de_page("dv_dau_nhuc", from_file,
        "Đau nhức cơ xương khớp —", "thông lại lưu thông không chỉ giảm đau tạm thời",
        "Cơn đau không phải là thứ chỉ cần chịu đựng hoặc uống thuốc giảm đau. Đau nhức trong YHCT thường do khí huyết ngưng trệ — không lưu thông được đến vùng đó. Điều trị là thông lại sự lưu thông.",
        "Đau vai gáy do ngồi lâu. Đau lưng dưới tái đi tái lại. Đau gối mỏi chân. Đau nhức do thời tiết. YHCT nhìn đây là khí huyết ứ trệ và/hoặc hàn thấp ngưng tụ. Điều trị kết hợp thuốc YHCT + châm cứu + trị liệu để giải phóng ứ trệ, tái lập lưu thông.",
        ["Đau vai gáy, cứng cổ sau ngồi làm việc lâu","Đau lưng dưới, tái đi tái lại","Đau gối, mỏi chân khi leo cầu thang","Đau nhức nặng hơn khi trời lạnh hoặc ẩm","Đã dùng nhiều thuốc giảm đau nhưng không bền"],
        ["Đau nhức mạn tính kéo dài hơn 3 tháng","Muốn giảm lệ thuộc thuốc giảm đau","Muốn phục hồi lưu thông khí huyết từ gốc"],
        [("dv_c1","Lộ trình C1"),("dv_tri_lieu","Châm cứu & Trị liệu"),("dv_bat_dau","Bắt đầu từ đâu")])

# ══ BẮT ĐẦU TỪ ĐÂU (BRIDGE DV) ══════════════════════════
@register("dv_bat_dau")
def c(from_file):
    paths = [
        (rel_path(from_file,"dv_c1"),"📋","Lộ trình C1 · Căn Bản","990k–1,49tr/tháng","Vấn đề nhẹ đến vừa, muốn bắt đầu có cấu trúc rõ ràng."),
        (rel_path(from_file,"dv_b2"),"🌿","Gói khởi đầu 7 ngày","299–490k","Chưa sẵn sàng khám ngay, muốn thử dưỡng sinh trước."),
        (rel_path(from_file,"dv_tri_lieu"),"🔮","Trị liệu không dùng thuốc","250–600k/buổi","Muốn thử châm cứu, xoa bóp, cứu ngải đơn lẻ trước."),
        (rel_path(from_file,"dv_c3"),"📍","Lộ trình từ xa C3","990k–1,8tr/tháng","Ở tỉnh khác hoặc Việt kiều — điều kiện đủ."),
        (rel_path(from_file,"dv_theo_van_de"),"🔍","Tìm theo vấn đề sức khỏe","","Biết mình đang gặp gì — tìm dịch vụ phù hợp."),
        (Z,"💬","Nhắn Zalo tư vấn trước","","Mô tả ngắn — đội ngũ định hướng không áp lực.","_blank"),
    ]
    cards_html = ""
    for item in paths:
        href, icon, title, price, desc = item[:5]
        target = item[5] if len(item) > 5 else None
        tgt_attr = ' target="' + target + '"' if target else ''
        price_html = '<div class="eyebrow" style="margin:4px 0;">' + price + '</div>' if price else ''
        cards_html += '<a href="' + href + '" class="card" style="text-decoration:none;color:inherit;"' + tgt_attr + '><div style="font-size:1.6rem;margin-bottom:var(--s2);">' + icon + '</div><div class="card-title">' + title + '</div>' + price_html + '<p class="card-desc">' + desc + '</p><div class="card-link">Xem →</div></a>'
    return dv_hero("Chưa biết nên chọn dịch vụ nào —", "tìm điểm bắt đầu đúng",
        "Không phải ai cũng cần bắt đầu từ cùng một điểm. 6 hướng đi khác nhau — chọn cái gần nhất với tình huống của bạn.", light=True) + \
    f'''<section class="section section--cream"><div class="wrap">
<div class="hub-grid sr d1">{cards_html}</div>
<div class="callout callout--sage sr d2" style="margin-top:var(--s6);">
  <p><strong>Vẫn chưa chắc?</strong> Cứ nhắn Zalo {P} mô tả ngắn tình trạng — đội ngũ hỏi thêm và gợi ý cụ thể hơn. Trao đổi trước không tạo bất kỳ ràng buộc nào.</p>
</div>
</div></section>'''

# ══ WELLNESS CIRCLE ═══════════════════════════════════════
@register("dv_wellness")
def c(from_file):
    cong_dong_href = rel_path(from_file, "about_cong_dong")
    m1_href = rel_path(from_file, "dv_m1")
    includes = [
        "Cẩm nang dưỡng sinh theo mùa — gửi đầu mỗi tháng: ăn gì, tránh gì, sinh hoạt ra sao",
        "Buổi chia sẻ nhóm trực tuyến với Thu Phong — 60–90 phút, có Q&A",
        "Thư viện video và âm thanh dưỡng sinh: thở, bấm huyệt tại nhà, khí công đơn giản",
        "Nhóm Zalo Circle riêng — hỏi đáp thực hành hàng ngày",
        "Ưu tiên đặt lịch và giảm phí khi cần lên lộ trình điều trị",
    ]
    return dv_hero("Sức khỏe không phải đích đến —", "sức khỏe là cách bạn sống mỗi ngày",
        "Wellness Circle là không gian dành cho những ai muốn tiếp tục đồng hành — không phải vì đang bệnh, mà vì muốn sống đúng cách.", light=True) + \
    f'''<section class="section section--white"><div class="wrap-md">
<div class="prose sr d1">
  <p>Nhiều người hoàn thành lộ trình điều trị tại Tâm Đạo và cảm thấy tốt hơn rõ rệt. Nhưng sau đó, không có nơi để duy trì — dần dần những thói quen cũ quay lại. Wellness Circle tồn tại để điều đó không xảy ra.</p>
</div>
<div style="background:var(--pale);border:1px solid var(--cream-2);border-radius:var(--r-xl);padding:var(--s6);margin-top:var(--s5);" class="sr d1">
  <div class="eyebrow" style="margin-bottom:var(--s4);">Thành viên Wellness Circle nhận được</div>
  {''.join(f'<div style="display:flex;gap:var(--s3);align-items:flex-start;margin-bottom:12px;"><span style="color:var(--gold);font-size:.9rem;flex-shrink:0;margin-top:2px;">◆</span><span style="font-size:.84rem;color:var(--ink-2);">{item}</span></div>' for item in includes)}
  <div style="border-top:1px solid var(--cream-2);padding-top:var(--s4);margin-top:var(--s4);">
    <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:var(--s3);">
      <div><div class="eyebrow" style="margin-bottom:4px;">Phí thành viên</div><p style="font-size:.9rem;color:var(--ink-2);">M1 Duy trì – <strong>390k/tháng</strong> &nbsp;|&nbsp; M2 Wellness Circle – <strong>790k/tháng</strong></p></div>
      <div style="display:flex;gap:10px;flex-wrap:wrap;">
        <a href="{Z}" class="btn btn-secondary" target="_blank">Tham gia qua Zalo →</a>
        <a href="{cong_dong_href}" class="btn btn-ghost">Cộng đồng Tâm Đạo →</a>
      </div>
    </div>
  </div>
</div>
</div></section>'''
