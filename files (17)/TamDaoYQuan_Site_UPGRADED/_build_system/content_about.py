"""content_about.py — Cụm Về Tâm Đạo Y Quán (18 trang)
Source: TamDaoYQuan_VeChungToi_18Trang.docx + ThuPhong_HoSoChuyenGia_docx.pdf
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_site import register, rel_path, build_hero, build_soft_cta, DISCLAIMER
from content_shared import *
from site_config import PAGES, BRAND

Z = BRAND["zalo"]
P = BRAND["phone"]

def dark(h1, em, sub, eye="Về Tâm Đạo Y Quán"):
    return build_hero(h1, em, sub, eyebrow=eye, dark=True)

def light(h1, em, sub, eye="Về Tâm Đạo Y Quán"):
    return build_hero(h1, em, sub, eyebrow=eye, dark=False)

def about_soft_cta(from_file):
    return build_soft_cta(from_file, [
        ("about_quy_trinh", "📋", "Quy trình khám", "5 giai đoạn — minh bạch từ đầu"),
        ("dv_hub", "🌿", "Dịch vụ", "Tìm lộ trình phù hợp"),
        ("lh_hub", "💬", "Liên hệ", "Trao đổi trước qua Zalo — không áp lực"),
    ])

# ══ HUB ══════════════════════════════════════════════════
@register("about_hub")
def c(from_file):
    cards_data = [
        ("about_gioi_thieu","🏮","red","Giới thiệu Tâm Đạo","Mô hình YHCT cá nhân hóa — ai phù hợp, điều tạo nên sự khác biệt.","Tìm hiểu"),
        ("about_thu_phong","👤","","Thu Phong — Chuyên gia YHCT","Người giữ chuyên môn và tinh thần của toàn hệ thống Tâm Đạo.","Tìm hiểu"),
        ("about_triet_ly","📖","sage","Triết lý thương hiệu","5 trụ định vị không thỏa hiệp — vì sao chữa đúng quan trọng hơn chữa nhanh.","Xem triết lý"),
        ("about_phuong_phap","🔬","","Phương pháp tiếp cận","Biện chứng luận trị — tại sao cùng triệu chứng cần điều trị khác nhau.","Đọc thêm"),
        ("about_quy_trinh","📋","ink","Quy trình khám 5 giai đoạn","Buổi khám sẽ diễn ra thế nào — minh bạch từng bước, không bí ẩn.","Xem quy trình"),
        ("about_vi_sao_chon","🛡️","red","Vì sao chọn Tâm Đạo","5 điều người bệnh nhận ra — và khi nào Tâm Đạo không phải lựa chọn đúng.","Đọc đánh giá"),
        ("about_nguyen_tac","⚖️","sage","Nguyên tắc hành nghề","6 nguyên tắc Tâm Đạo giữ bất kể áp lực — công khai và không thỏa hiệp.","Xem nguyên tắc"),
        ("about_dieu_khong_lam","⛔","","Điều Tâm Đạo không làm","Ranh giới đạo nghề rõ ràng — biết điều không làm cũng quan trọng như biết điều nên làm.","Đọc thêm"),
        ("about_faq","❓","ink","Câu hỏi thường gặp","Chi phí, thời gian, điều trị kéo dài bao lâu, Tây y song song — giải đáp thẳng thắn.","Xem FAQ"),
    ]
    cards = "".join(hub_card(rel_path(from_file, k), icon, t, d, lt, f"card-icon--{cls}" if cls else "") for k, icon, cls, t, d, lt in cards_data)
    thu_phong_href = rel_path(from_file, "about_thu_phong")
    quy_trinh_href = rel_path(from_file, "about_quy_trinh")
    dv_href = rel_path(from_file, "dv_hub")
    return dark("Nơi người bệnh được hiểu —", "trước khi được chữa",
        "Tâm Đạo Y Quán là mô hình YHCT cá nhân hóa tại Hà Nội — biện chứng luận trị, dưỡng sinh là gốc, đồng hành thật sự sau khám.", eye="心 道 醫 館") + \
        '<section class="section section--cream"><div class="wrap">' + \
        '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:var(--s3);background:var(--white);border:1px solid var(--cream-2);border-radius:var(--r-xl);padding:var(--s5);margin-bottom:var(--s7);" class="sr">' + \
        ''.join(f'<div style="text-align:center;"><div style="font-family:var(--f-serif);font-size:1.7rem;color:var(--red);font-weight:300;margin-bottom:6px;">{n}</div><div style="font-size:.78rem;font-weight:600;color:var(--ink);margin-bottom:4px;">{t}</div><p style="font-size:.72rem;color:var(--ink-4);">{d}</p></div>'
              for n, t, d in [("I","Biện chứng luận trị","Không kê đơn theo tên bệnh — kê theo thể bệnh riêng"), ("II","Giải thích cơ chế","Người bệnh hiểu tại sao — không chỉ nhận đơn"), ("III","Dưỡng sinh cá nhân hóa","4 trụ cột theo thể bệnh và mùa"), ("IV","Đồng hành sau khám","Theo dõi, điều chỉnh — không bỏ rơi")]) + \
        '</div>' + \
        '<div class="section-header section-header--center sr"><div class="eyebrow">Khám phá</div><h2 class="section-title sr d1">Hiểu sâu hơn về Tâm Đạo</h2></div>' + \
        f'<div class="hub-grid sr d1">{cards}</div>' + \
        f'<div style="background:var(--ink);border-radius:var(--r-xl);padding:var(--s6) var(--s8);display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:var(--s4);margin-top:var(--s7);" class="sr d2">' + \
        f'<div><div class="eyebrow eyebrow--pale" style="margin-bottom:8px;">Thu Phong · Chuyên gia YHCT</div><blockquote style="font-family:var(--f-serif);font-size:clamp(1rem,2vw,1.4rem);font-style:italic;font-weight:300;color:var(--cream);line-height:1.5;max-width:560px;">\"Tôi không điều trị bệnh.<br>Tôi điều trị người bệnh.\"</blockquote></div>' + \
        f'<div style="display:flex;flex-direction:column;gap:10px;flex-shrink:0;"><a href="{thu_phong_href}" class="btn btn-ink-inv">Tìm hiểu Thu Phong →</a><a href="{quy_trinh_href}" class="btn btn-ink-inv">Xem quy trình khám →</a><a href="{dv_href}" class="btn btn-ink-inv">Xem dịch vụ →</a></div>' + \
        '</div></div></section>'

# ══ 01: GIỚI THIỆU ══════════════════════════════════════
@register("about_gioi_thieu")
def c(from_file):
    lh_href = rel_path(from_file, "lh_hub")
    triet_ly_href = rel_path(from_file, "about_triet_ly")
    thu_phong_href = rel_path(from_file, "about_thu_phong")
    return dark("Tâm Đạo Y Quán —", "Y học cổ truyền cá nhân hóa tại Hà Nội",
        "Phòng khám YHCT chuyên sâu — biện chứng luận trị làm nền, dưỡng sinh làm gốc, đồng hành dài hạn làm phương pháp.") + \
    f'''<section class="section section--white"><div class="wrap">
<div style="display:grid;grid-template-columns:1fr 340px;gap:var(--s8);align-items:start;">
  <div>
    <div class="eyebrow sr">Tâm Đạo Y Quán là gì</div>
    <h2 class="section-title sr d1" style="margin:var(--s2) 0 var(--s4);">Không đơn thuần là phòng khám Đông y</h2>
    <div class="prose sr d2">
      <p>Tâm Đạo Y Quán là mô hình chăm sóc sức khỏe cá nhân hóa xây trên nền tảng Y học cổ truyền — lấy dưỡng sinh làm gốc, biện chứng luận trị làm chuẩn, và đồng hành dài hạn làm phương pháp.</p>
      <p>Ba trụ cột chuyên môn hoạt động đồng thời: Y học cổ truyền (tứ chẩn, biện chứng, thuốc thang, châm cứu, trị liệu) — Dưỡng sinh theo thể trạng (ăn, ngủ, vận động, cảm xúc theo 4 mùa) — Dinh dưỡng lâm sàng hỗ trợ khi phù hợp.</p>
      <p>Hai cơ sở tại Hà Nội: <strong>Trần Quốc Hoàn – Cầu Giấy</strong> và <strong>Vinhomes Gardenia – Cầu Diễn</strong>.</p>
    </div>
    <div class="section-header" style="margin-top:var(--s6);margin-bottom:var(--s4);"><div class="eyebrow sr">Tâm Đạo dành cho ai</div><h3 class="section-title sr d1" style="font-size:1.3rem;margin-top:8px;">Phù hợp và không phù hợp</h3></div>
    {pros_cons(
        ["Có vấn đề mạn tính chưa giải quyết được: mất ngủ, mệt mỏi, tiêu hóa, đau nhức, căng thẳng",
         "Muốn hiểu cơ thể mình trước khi điều trị — không chỉ nhận đơn thuốc rồi về",
         "Cần lộ trình cá nhân hóa, có theo dõi thật sự — không điều trị đại trà",
         "Muốn xây nền sức khỏe bền — không chỉ cắt triệu chứng tạm thời",
         "Đang điều trị Tây y và muốn bổ sung YHCT đúng cách"],
        ["Cần can thiệp cấp cứu y tế ngay lập tức",
         "Chỉ muốn giải pháp nhanh trong vài ngày",
         "Không muốn thay đổi bất kỳ thói quen nào",
         "Muốn được cam kết chắc chắn khỏi bệnh"]
    )}
    <div class="callout" style="margin-top:var(--s5);" ><p><strong>Không phải ai đến Tâm Đạo cũng nhận đơn thuốc ngay.</strong> Có người cần điều chỉnh dưỡng sinh trước. Có người cần khám kỹ hơn trước khi xây phác đồ. Tâm Đạo không vội — và điều đó là có chủ ý.</p></div>
    <div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
      <a href="{triet_ly_href}" class="btn btn-secondary">Xem triết lý điều trị →</a>
      <a href="{thu_phong_href}" class="btn btn-ghost">Tìm hiểu Thu Phong →</a>
    </div>
  </div>
  <div class="sr d2">
    <div class="card" style="margin-bottom:var(--s4);">
      <div class="eyebrow" style="margin-bottom:var(--s3);">Hành trình 5 bước</div>
      {stepper_block([
          ("Nhận biết","Người bệnh kể triệu chứng, lối sống, tiền sử — được lắng nghe đầy đủ."),
          ("Biện chứng","Tứ chẩn đủ 4 pháp: quan sát, nghe, hỏi, bắt mạch — xác định thể bệnh."),
          ("Giải thích","Người bệnh hiểu cơ chế: tại sao cơ thể đang như vậy."),
          ("Điều trị","Thuốc + trị liệu + dưỡng sinh cá nhân hóa theo thể bệnh riêng."),
          ("Đồng hành","Theo dõi tiến triển, điều chỉnh phác đồ, hỗ trợ duy trì lâu dài."),
      ])}
    </div>
    <div class="card" style="background:var(--ink);">
      <div style="font-size:.72rem;color:rgba(184,135,42,.6);font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px;">Liên hệ trước</div>
      <p style="font-size:.82rem;color:rgba(239,231,212,.6);margin-bottom:var(--s3);">Nhắn Zalo mô tả ngắn tình trạng — đội ngũ định hướng sơ bộ không áp lực.</p>
      <a href="{Z}" class="btn btn-ink-inv" style="width:100%;justify-content:center;font-size:.78rem;" target="_blank">Nhắn Zalo {P} →</a>
    </div>
  </div>
</div>
</div></section>'''

# ══ 02: CÂU CHUYỆN THƯƠNG HIỆU ══════════════════════════
@register("about_cau_chuyen")
def c(from_file):
    triet_ly_href = rel_path(from_file, "about_triet_ly")
    thu_phong_href = rel_path(from_file, "about_thu_phong")
    cong_dong_href = rel_path(from_file, "about_cong_dong")
    return dark("Vì sao Tâm Đạo chọn đi chậm —", "câu chuyện thương hiệu",
        "Tâm Đạo ra đời không phải vì thị trường cần thêm một phòng khám. Mà vì một câu hỏi không thể bỏ qua.") + \
    f'''<section class="section section--white"><div class="wrap-md">
<div class="prose sr d1">
  <p>Có những người bệnh đã đi nhiều nơi trước khi đến với Tâm Đạo. Họ không thiếu đơn thuốc. Họ thiếu một người ngồi xuống giải thích tại sao cơ thể họ lại như vậy.</p>
  <p>Tâm Đạo ra đời không phải vì thị trường cần thêm một phòng khám Đông y. Tâm Đạo ra đời vì Thu Phong nhận ra: phần lớn những người đang đau khổ không cần thuốc mạnh hơn — họ cần được hiểu đúng hơn.</p>
</div>
<div style="background:var(--pale);border:1px solid var(--cream-2);border-radius:var(--r-xl);padding:var(--s6);margin:var(--s6) 0;" class="sr d1">
  <div class="eyebrow eyebrow--red" style="margin-bottom:var(--s3);">Điều thị trường đang làm mà Tâm Đạo không đi theo</div>
  <div style="display:flex;flex-direction:column;gap:0;border-radius:var(--r-md);overflow:hidden;">
    {''.join(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:0;border-bottom:1px solid var(--cream-2);"><div style="padding:var(--s3) var(--s4);background:var(--white);border-right:1px solid var(--cream-2);font-size:.83rem;color:var(--ink-3);">{a}</div><div style="padding:var(--s3) var(--s4);background:var(--pale);font-size:.83rem;color:var(--ink-2);">{b}</div></div>'
          for a, b in [
              ("Kê đơn theo tên bệnh — cùng triệu chứng cùng đơn", "Tâm Đạo: biện chứng riêng — cùng triệu chứng, khác thể bệnh, khác phác đồ"),
              ("Điều trị xong rồi thôi — không có theo dõi", "Tâm Đạo: theo dõi định kỳ, hỗ trợ giữa các lần, điều chỉnh theo tiến triển"),
              ("Bán bằng nỗi sợ: \"càng để lâu càng nguy hiểm\"", "Tâm Đạo: người bệnh quyết định khi đã hiểu đủ — không khi đang sợ"),
          ])}
  </div>
</div>
<div class="prose sr d2">
  <h3>Vì sao chọn con đường chậm</h3>
  <p>Nhiều người hỏi: sao không mở rộng nhanh hơn? Thu Phong đã thấy những gì xảy ra khi mở rộng nhanh hơn khả năng kiểm soát chất lượng — những ca bệnh bị điều trị sai thể, triệu chứng tắt mà nền thể trạng không phục hồi. Vài tháng sau người bệnh quay lại, nặng hơn.</p>
  <p><strong>Tâm Đạo chọn chậm không phải vì không thể nhanh. Mà vì biết cái giá của việc nhanh không đúng cách.</strong></p>
</div>
<div style="background:var(--ink);border-radius:var(--r-xl);padding:var(--s6) var(--s7);margin:var(--s6) 0;" class="sr d2">
  <blockquote style="font-family:var(--f-serif);font-size:clamp(1rem,1.8vw,1.4rem);font-style:italic;font-weight:300;color:var(--cream);line-height:1.55;text-align:center;max-width:600px;margin:0 auto;">
    \"Người bệnh không phải khách hàng cần được thuyết phục mua dịch vụ.<br>Họ là người đang cần được hiểu trước khi được chữa.\"
    <span style="font-size:.78rem;font-style:normal;color:rgba(184,135,42,.55);display:block;margin-top:var(--s3);">— Thu Phong · Chuyên gia YHCT Tâm Đạo Y Quán</span>
  </blockquote>
</div>
<div class="prose sr d3">
  <h3>Những điều không thể thỏa hiệp</h3>
  {''.join(f'<div style="display:flex;gap:var(--s3);align-items:flex-start;margin-bottom:12px;"><span style="color:var(--gold);font-size:1rem;flex-shrink:0;margin-top:2px;">◆</span><span style="font-size:.87rem;color:var(--ink-3);">{t}</span></div>'
        for t in ["Biện chứng trước khi kê đơn — dù mất nhiều thời gian hơn",
                  "Giải thích cơ chế cho người bệnh — dù không ai yêu cầu",
                  "Không hứa điều không chắc — dù có thể mất người bệnh ngay buổi đầu",
                  "Không dùng nỗi sợ để bán — dù đó là cách dễ nhất để chốt dịch vụ",
                  "Theo dõi sau khám là nghĩa vụ — không phải dịch vụ bổ sung"])}
</div>
<div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr">
  <a href="{triet_ly_href}" class="btn btn-secondary">Xem triết lý thương hiệu →</a>
  <a href="{thu_phong_href}" class="btn btn-ghost">Tìm hiểu Thu Phong →</a>
  <a href="{cong_dong_href}" class="btn btn-ghost">Cộng đồng Tâm Đạo →</a>
</div>
</div></section>'''

# ══ 03: TRIẾT LÝ ════════════════════════════════════════
@register("about_triet_ly")
def c(from_file):
    nguyen_tac_href = rel_path(from_file, "about_nguyen_tac")
    dieu_khong_lam_href = rel_path(from_file, "about_dieu_khong_lam")
    quy_trinh_href = rel_path(from_file, "about_quy_trinh")
    principles = [
        ("#8D2C1D","white","1","Chữa cho đúng – không chữa cho nhanh",
         "Tốc độ không phải thước đo duy nhất của điều trị tốt. Điều trị sai còn hại hơn không điều trị.",
         "Không kê đơn khi chưa biện chứng xong — dù người bệnh sốt ruột. Không có đơn thuốc mẫu cho bất kỳ triệu chứng nào."),
        ("#B8872A","white","2","Dưỡng sinh là gốc – thuốc là trợ lực",
         "Thuốc hỗ trợ cải thiện triệu chứng. Nhưng nếu lối sống không điều chỉnh — thuốc chỉ giải quyết bề mặt.",
         "Mọi phác đồ đều đi kèm bộ dưỡng sinh cá nhân hóa: ăn gì, tránh gì, sinh hoạt ra sao. Đây là một nửa phác đồ — không phải lời dặn thêm."),
        ("#3A5A32","white","3","Mỗi người là một thể bệnh riêng",
         "Biện chứng luận trị là nền tảng phân biệt YHCT đích thực với việc đưa thuốc theo tên bệnh.",
         "Ba người cùng mất ngủ: Người A — Can khí uất kết. Người B — Tâm Thận bất giao. Người C — Đàm nhiệt nhiễu Tâm. Ba phác đồ hoàn toàn khác nhau."),
        ("#3D2A1E","white","4","Đồng hành dài hạn",
         "Điều trị không kết thúc sau khi kê đơn. Cơ thể thay đổi — phác đồ phải thay đổi theo.",
         "Mỗi lộ trình có lịch theo dõi định kỳ. Đội ngũ hỗ trợ qua Zalo giữa các lần khám. Phác đồ điều chỉnh theo tiến triển thực tế."),
        ("#EFE7D4","var(--ink-2)","5","Không thương mại hóa nỗi đau",
         "Người bệnh không phải đối tượng bán hàng. Nỗi đau của họ không phải đòn bẩy để chốt dịch vụ.",
         "Không viết nội dung \"càng để lâu càng nguy hiểm\". Không ép đặt lịch. Không biến buổi giải thích thành buổi chốt sale."),
    ]
    items_html = ""
    for bg, tc, num, title, explain, practice in principles:
        items_html += f'''<div style="display:grid;grid-template-columns:80px 1fr;border-bottom:1px solid var(--cream-2);">
  <div style="background:{bg};display:flex;align-items:center;justify-content:center;padding:var(--s5);">
    <span style="font-family:var(--f-serif);font-size:1.8rem;color:{tc};font-weight:300;">{num}</span>
  </div>
  <div style="padding:var(--s5);">
    <div style="font-family:var(--f-serif);font-size:1.05rem;color:var(--ink);margin-bottom:6px;">{title}</div>
    <p style="font-size:.83rem;color:var(--ink-3);line-height:1.65;margin-bottom:8px;">{explain}</p>
    <div style="display:flex;gap:6px;align-items:flex-start;">
      <span style="color:var(--gold);font-size:.75rem;flex-shrink:0;margin-top:2px;">→</span>
      <span style="font-size:.8rem;color:var(--ink-4);font-style:italic;">{practice}</span>
    </div>
  </div>
</div>'''
    return dark("Chữa cho đúng —", "5 nguyên tắc không thể thỏa hiệp",
        "Không phải khẩu hiệu. Không phải tuyên ngôn treo tường. Đây là 5 nguyên tắc quyết định cách Thu Phong và đội ngũ ứng xử trong mỗi tình huống thật.") + \
    f'''<section class="section section--white"><div class="wrap-md">
<div style="border:1px solid var(--cream-2);border-radius:var(--r-xl);overflow:hidden;" class="sr d1">{items_html}</div>
<div style="margin-top:var(--s6);" class="sr d2">
  {faq_block([
      ("Tại sao lại có thể cần điều trị chậm hơn?","Cơ thể không hỏng trong một ngày và không thể phục hồi trong một ngày. Điều trị đúng có nghĩa là can thiệp vào cơ chế mất cân bằng thật sự — không phải chỉ tắt triệu chứng bề mặt. Với các vấn đề mạn tính tích lũy nhiều năm, 2–4 tháng là kỳ vọng thực tế."),
      ("Tâm Đạo không cam kết chữa khỏi — vậy tôi biết dựa vào gì?","Điều Tâm Đạo cam kết: biện chứng đúng trước khi kê đơn, giải thích cơ chế trong mỗi buổi khám, theo dõi định kỳ, và điều chỉnh phác đồ theo tiến triển thực tế. Đây là những điều có thể kiểm chứng — không phải lời hứa mơ hồ."),
      ("Dưỡng sinh có bắt buộc không?","Không bắt buộc — nhưng không có dưỡng sinh đúng thể bệnh, hiệu quả điều trị sẽ hạn chế. Nếu tiếp tục ngủ sai nhịp, ăn sai tạng, căng thẳng kéo dài — thuốc tốt đến đâu cũng khó phát huy tác dụng bền vững."),
  ])}
</div>
<div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
  <a href="{nguyen_tac_href}" class="btn btn-secondary">Xem nguyên tắc hành nghề →</a>
  <a href="{dieu_khong_lam_href}" class="btn btn-ghost">Điều Tâm Đạo không làm →</a>
  <a href="{quy_trinh_href}" class="btn btn-ghost">Xem quy trình khám →</a>
</div>
</div></section>'''

# ══ 04: GIÁ TRỊ CỐT LÕI ════════════════════════════════
@register("about_gia_tri")
def c(from_file):
    nt_href = rel_path(from_file, "about_nguyen_tac")
    values = [
        ("I","Chính trực","Không nói quá khả năng điều trị. Không hứa điều mình không chắc.",
         "Khi không chắc, nói không chắc. Khi không biết, nói không biết. Khi không thể giúp, nói rõ và chuyển tuyến phù hợp."),
        ("II","Cá nhân hóa","Mỗi người bệnh là một thể bệnh khác nhau. Mỗi phác đồ phải có logic riêng.",
         "Hai người cùng mất ngủ nhận hai phác đồ khác nhau. Cùng một người bệnh, phác đồ tháng này khác tháng trước vì cơ thể đã thay đổi."),
        ("III","Trách nhiệm","Có trách nhiệm với lời nói, toa thuốc, nội dung công khai và trải nghiệm người bệnh.",
         "Theo dõi tiến triển sau kê đơn. Chủ động liên hệ khi đến mốc tái khám. Nhận phản hồi không tốt và điều chỉnh phác đồ."),
        ("IV","Điềm tĩnh","Không làm việc bằng cảm xúc nóng vội. Không chạy theo ồn ào của thị trường.",
         "Mọi câu trả lời được suy nghĩ trước khi nói. Không bị áp lực của người bệnh sốt ruột mà vội kết luận sai."),
        ("V","Nhân văn","Nhìn người bệnh như một con người trọn vẹn — không chỉ là ca bệnh.",
         "Dưỡng sinh được xây phù hợp với thực tế cuộc sống từng người — không phải lý tưởng mà không ai làm được."),
        ("VI","Bền vững","Ưu tiên phục hồi nền tảng lâu dài. Không đánh đổi tương lai sức khỏe để có kết quả ngắn hạn.",
         "Không mở rộng nhanh khi chất lượng chuyên môn chưa theo kịp. Không nhận nhiều ca hơn khả năng theo dõi tốt."),
        ("VII","Học hỏi liên tục","Giữ gốc từ lý luận Đông y kinh điển. Liên tục cập nhật chuyên môn và cách lý giải phù hợp người hiện đại.",
         "Thu Phong và đội ngũ thường xuyên review lại ca bệnh. Nội dung công khai được cập nhật khi kiến thức chuyên môn cập nhật."),
    ]
    grid = '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:var(--s4);margin-top:var(--s5);">'
    for num, title, desc, practice in values:
        grid += f'<div class="card card--cream sr d1"><div style="font-family:var(--f-serif);font-size:2.2rem;color:var(--red);font-weight:300;margin-bottom:var(--s2);">{num}</div><div class="card-title" style="margin-bottom:8px;">{title}</div><p class="card-desc" style="margin-bottom:10px;">{desc}</p><div style="font-size:.75rem;color:var(--ink-4);font-style:italic;border-top:1px solid var(--cream-2);padding-top:10px;">→ {practice}</div></div>'
    grid += '</div>'
    return dark("7 giá trị không thể thỏa hiệp —", "biểu hiện trong từng hành động",
        "Không phải khẩu hiệu treo tường. Đây là những nguyên tắc sống của Tâm Đạo — biểu hiện trong từng cuộc trò chuyện với người bệnh, từng bài nội dung, từng quyết định vận hành.") + \
    f'<section class="section section--white"><div class="wrap">{grid}<div style="margin-top:var(--s5);"><a href="{nt_href}" class="btn btn-secondary">Xem nguyên tắc hành nghề →</a></div></div></section>'

# ══ 05: THU PHONG ════════════════════════════════════════
@register("about_thu_phong")
def c(from_file):
    quy_trinh_href = rel_path(from_file, "about_quy_trinh")
    triet_ly_href = rel_path(from_file, "about_triet_ly")
    phuong_phap_href = rel_path(from_file, "about_phuong_phap")
    return dark("Thu Phong —", "Người thực hành YHCT có trách nhiệm",
        "Chuyên gia Y học cổ truyền với gần 15 năm hành nghề. Người giữ chuyên môn, tinh thần và chuẩn đạo nghề của toàn hệ thống Tâm Đạo Y Quán.", eye="Thu Phong · Chuyên gia YHCT") + \
    f'''<section class="section section--white"><div class="wrap">
<div style="display:grid;grid-template-columns:380px 1fr;gap:var(--s8);align-items:start;">
  <div class="sr d1">
    <div style="aspect-ratio:4/5;border-radius:var(--r-xl);background:linear-gradient(135deg,var(--cream),var(--cream-2));display:flex;align-items:center;justify-content:center;border:1px solid var(--cream-2);margin-bottom:var(--s4);">
      <div style="text-align:center;font-family:var(--f-serif);font-size:5rem;color:rgba(184,135,42,.15);">T<small style="font-size:.5rem;color:var(--ink-4);display:block;margin-top:12px;">[Ảnh Thu Phong]</small></div>
    </div>
    <div class="card">
      <div class="eyebrow" style="margin-bottom:var(--s3);">Thông tin nhận diện</div>
      {''.join(f'<div style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid var(--cream-2);"><span style="font-size:.78rem;color:var(--ink-4);">{k}</span><span style="font-size:.78rem;color:var(--ink-2);font-weight:500;">{v}</span></div>'
            for k, v in [("Họ tên đầy đủ","Nguyễn Thị Phong"),("Tên thương hiệu","Thu Phong"),("Năm sinh","1990"),("Kinh nghiệm","Gần 15 năm hành nghề"),("Số CCHN","026953/HNO-CCHN"),("Cấp CCHN","03/05/2019"),("Hội nghề nghiệp","Phó CT Chi hội Da liễu – Hội Nam Y VN")])}
    </div>
  </div>
  <div>
    <div class="eyebrow sr">Tuyên ngôn hành nghề</div>
    <blockquote class="pull sr d1" style="margin:var(--s2) 0 var(--s5);">\"Tôi không điều trị bệnh.<br>Tôi điều trị người bệnh.\"</blockquote>
    <div class="prose sr d2">
      <p>Thu Phong là người thực hành Y học cổ truyền theo hướng cá nhân hóa, lấy biện chứng luận trị làm nền tảng, dưỡng sinh làm gốc và đồng hành dài hạn làm phương pháp. Trong hành trình làm nghề, Thu Phong không chọn con đường khám chữa nhanh, không lấy việc xử lý triệu chứng trước mắt làm mục tiêu duy nhất.</p>
      <p>Càng đi sâu trong nghề, Thu Phong càng nhận ra: cùng một triệu chứng chưa chắc cùng một gốc bệnh; cùng một chẩn đoán chưa chắc cùng một thể bệnh; cùng một cách điều trị không thể áp cho tất cả mọi người.</p>
    </div>
    <div style="display:flex;flex-direction:column;gap:0;border:1px solid var(--cream-2);border-radius:var(--r-lg);overflow:hidden;margin:var(--s5) 0;" class="sr d2">
      <div style="background:var(--cream);padding:12px var(--s4);font-size:.72rem;font-weight:600;color:var(--ink-4);letter-spacing:.08em;text-transform:uppercase;">Cách Thu Phong làm việc với người bệnh</div>
      {''.join(f'<div style="display:grid;grid-template-columns:200px 1fr;border-bottom:1px solid var(--cream-2);"><div style="padding:12px var(--s4);background:var(--pale);font-size:.82rem;font-weight:500;color:var(--ink-2);">{k}</div><div style="padding:12px var(--s4);font-size:.81rem;color:var(--ink-3);">{v}</div></div>'
            for k, v in [
                ("Lắng nghe toàn diện","Không vội hỏi \"bị gì?\" — hỏi \"kể tôi nghe anh/chị đang trải qua gì\""),
                ("Giải thích cơ chế","Người bệnh luôn được nghe \"tại sao\" trước khi nghe \"phải làm gì\""),
                ("Biện chứng trước kê đơn","Không có đơn thuốc nào được kê khi chưa đủ tứ chẩn"),
                ("Không hứa điều không chắc","\"Tôi kỳ vọng cải thiện trong 4–6 tuần — nhưng sẽ điều chỉnh nếu cơ thể nói khác\""),
                ("Đồng hành sau khám","Người bệnh có thể nhắn hỏi giữa các lần khám — không tự xử lý một mình"),
            ])}
    </div>
    <div class="section-header" style="margin-top:var(--s6);margin-bottom:var(--s4);" ><div class="eyebrow sr">Bằng cấp & Chứng chỉ</div></div>
    <div class="prose sr d3">
      <ul>
        <li><strong>Văn bằng:</strong> Y sĩ Y học cổ truyền</li>
        <li><strong>Chứng chỉ hành nghề:</strong> 026953/HNO-CCHN · Phạm vi: Khám bệnh, chữa bệnh bằng Y học cổ truyền · Cấp: 03/05/2019</li>
        <li>Chứng chỉ Dinh dưỡng – Viện Dinh dưỡng Quốc gia</li>
        <li>Chứng chỉ đo kinh lạc bằng phương pháp YHCT</li>
        <li>Chứng chỉ Châm cứu – Trung Quốc</li>
        <li>Đào tạo chuyên sâu về Dưỡng sinh toàn diện</li>
        <li><strong>Hội nghề nghiệp:</strong> Phó Chủ tịch Chi hội Da liễu – Hội Nam Y Việt Nam</li>
      </ul>
    </div>
    <div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr">
      <a href="{quy_trinh_href}" class="btn btn-secondary">Xem quy trình khám →</a>
      <a href="{triet_ly_href}" class="btn btn-ghost">Triết lý hành nghề →</a>
      <a href="{Z}" class="btn btn-ghost" target="_blank">Nhắn Zalo {P}</a>
    </div>
  </div>
</div>
</div></section>'''

# ══ 06: ĐỘI NGŨ CHUYÊN MÔN ══════════════════════════════
@register("about_doi_ngu_cm")
def c(from_file):
    dh_href = rel_path(from_file, "about_doi_ngu_dh")
    thu_phong_href = rel_path(from_file, "about_thu_phong")
    roles = [
        ("👨‍⚕️","red","Chuyên gia YHCT","Biện chứng, kê đơn, theo dõi lâm sàng, giải thích cơ chế cho người bệnh trong từng buổi khám."),
        ("🔮","","Trị liệu viên","Châm cứu, xoa bóp bấm huyệt, cứu ngải, giác hơi. Hỗ trợ trị liệu không dùng thuốc theo phác đồ."),
        ("💬","sage","Tư vấn & CSKH","Định hướng ban đầu, theo dõi sau khám, hỗ trợ qua Zalo giữa các lần khám."),
        ("🏮","ink","Lễ tân","Đón tiếp, tạo cảm giác an tâm từ phút đầu, thu thập thông tin cơ bản."),
        ("⚙️","","Vận hành","Đảm bảo thuốc đúng toa, đúng người, đúng hạn dùng — hậu cần phòng khám chạy đúng."),
    ]
    cards = "".join(f'<div class="card"><div class="card-icon card-icon--{cls}">{icon}</div><div class="card-title">{title}</div><p class="card-desc">{desc}</p></div>' for icon, cls, title, desc in roles)
    return dark("Đội ngũ chuyên môn —", "hệ thống hỗ trợ đằng sau mỗi ca điều trị",
        "Khi đến Tâm Đạo, anh/chị không chỉ gặp một người. Có một đội ngũ với vai trò rõ ràng — mỗi người đảm bảo một phần trong hành trình của người bệnh diễn ra đúng như mong đợi.") + \
    f'''<section class="section section--white"><div class="wrap">
<div class="hub-grid sr d1">{cards}</div>
<div style="background:var(--pale);border:1px solid var(--cream-2);border-radius:var(--r-xl);padding:var(--s6);margin-top:var(--s6);" class="sr d2">
  <div class="eyebrow" style="margin-bottom:var(--s3);">Nguyên tắc xây đội ngũ</div>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:var(--s4);">
    {''.join(f'<div><div style="font-family:var(--f-serif);font-size:1rem;font-weight:500;color:var(--ink);margin-bottom:6px;">{t}</div><p style="font-size:.8rem;color:var(--ink-4);">{d}</p></div>'
          for t, d in [
              ("Tuyển chọn theo giá trị trước, kỹ năng sau","Sự điềm tĩnh, biết giới hạn, lắng nghe trước khi phản hồi — đánh giá trước khi phỏng vấn kỹ năng."),
              ("Đào tạo nội bộ về chuẩn ngôn ngữ","Không ai làm việc tại Tâm Đạo mà chưa hiểu triết lý điều trị và chuẩn giao tiếp với người bệnh."),
              ("Nhất quán trong từng điểm chạm","Từ lễ tân đến CSKH — người bệnh cảm nhận cùng một tinh thần Tâm Đạo, bất kể gặp ai."),
          ])}
  </div>
</div>
<div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
  <a href="{dh_href}" class="btn btn-secondary">Đội ngũ đồng hành →</a>
  <a href="{thu_phong_href}" class="btn btn-ghost">Tìm hiểu Thu Phong →</a>
</div>
</div></section>'''

# ══ 07: ĐỘI NGŨ ĐỒNG HÀNH ══════════════════════════════
@register("about_doi_ngu_dh")
def c(from_file):
    quy_trinh_href = rel_path(from_file, "about_quy_trinh")
    milestones = [
        ("Ngày 3","Đội ngũ hỏi thăm phản ứng với phác đồ — có không thoải mái gì không?"),
        ("Ngày 7","Kiểm tra tiến triển dưỡng sinh — đang làm được đến đâu, cần điều chỉnh gì?"),
        ("Tuần 2–3","Nhắc tái khám và hỗ trợ chuẩn bị câu hỏi trước khi gặp bác sĩ."),
        ("Tái khám","Đội ngũ theo dõi và cập nhật tiến triển vào hồ sơ người bệnh trước buổi khám."),
        ("Khi ổn định","Chuyển sang gói duy trì M1 — dưỡng sinh theo mùa, ít cần can thiệp hơn."),
    ]
    return dark("Đội ngũ đồng hành —", "người bệnh không bị bỏ lại",
        "Không bỏ rơi sau buổi khám đầu là nguyên tắc, không phải lời hứa.") + \
    f'''<section class="section section--white"><div class="wrap-md">
<div class="prose sr d1">
  <p>Sau mỗi buổi khám tại Tâm Đạo, người bệnh nhận được phác đồ bằng văn bản, hướng dẫn dưỡng sinh cụ thể và lịch tái khám rõ. CSKH follow-up theo mốc đã hẹn — không phải để bán thêm, mà để đảm bảo người bệnh đang đi đúng hướng.</p>
</div>
<div style="margin-top:var(--s5);">
  <div class="eyebrow sr" style="margin-bottom:var(--s4);">Các mốc đồng hành</div>
  <div style="border:1px solid var(--cream-2);border-radius:var(--r-lg);overflow:hidden;" class="sr d1">
    {''.join(f'<div style="display:grid;grid-template-columns:100px 1fr;border-bottom:1px solid var(--cream-2);"><div style="background:var(--cream);padding:var(--s3) var(--s4);display:flex;align-items:center;justify-content:center;"><span style="font-size:.78rem;font-weight:600;color:var(--red);text-align:center;">{time}</span></div><div style="padding:var(--s3) var(--s4);font-size:.84rem;color:var(--ink-3);">{desc}</div></div>'
          for time, desc in milestones)}
  </div>
</div>
<div class="callout callout--sage" style="margin-top:var(--s5);" ><p>Người bệnh có thể nhắn hỏi bất kỳ lúc nào qua Zalo — không cần chờ đến lịch tái khám. Đội ngũ tiếp nhận và chuyển đến người phụ trách ca.</p></div>
<div style="margin-top:var(--s4);"><a href="{quy_trinh_href}" class="btn btn-secondary">Xem quy trình đầy đủ →</a></div>
</div></section>'''

# ══ 08: KHÔNG GIAN ══════════════════════════════════════
@register("about_khong_gian")
def c(from_file):
    lh_href = rel_path(from_file, "lh_co_so")
    ban_do_href = rel_path(from_file, "lh_ban_do")
    return dark("Không gian phòng khám —", "nhỏ · yên · ấm · không vội",
        "Tâm Đạo không xây không gian lớn, ồn ào để gây ấn tượng. Chúng tôi xây không gian đủ để người bệnh cảm thấy được chú ý.") + \
    f'''<section class="section section--white"><div class="wrap">
<div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s5);" class="sr d1">
  <div class="card">
    <div class="eyebrow" style="margin-bottom:var(--s3);">Cơ sở 1 · Cầu Giấy</div>
    <h3 style="font-family:var(--f-serif);font-size:1.3rem;font-weight:400;color:var(--ink);margin-bottom:var(--s3);">Trần Quốc Hoàn</h3>
    <div style="background:var(--cream-2);border-radius:var(--r-md);height:200px;display:flex;align-items:center;justify-content:center;color:var(--ink-4);font-size:.8rem;margin-bottom:var(--s3);">[Ảnh không gian thật · Cơ sở Cầu Giấy]</div>
    <p style="font-size:.83rem;color:var(--ink-3);">📍 Trần Quốc Hoàn, Cầu Giấy, Hà Nội<br>⏰ T2–T6: 8h–18h · T7: 8h–12h<br>📱 {P}</p>
  </div>
  <div class="card">
    <div class="eyebrow eyebrow--sage" style="margin-bottom:var(--s3);">Cơ sở 2 · Cầu Diễn</div>
    <h3 style="font-family:var(--f-serif);font-size:1.3rem;font-weight:400;color:var(--ink);margin-bottom:var(--s3);">Vinhomes Gardenia</h3>
    <div style="background:var(--cream-2);border-radius:var(--r-md);height:200px;display:flex;align-items:center;justify-content:center;color:var(--ink-4);font-size:.8rem;margin-bottom:var(--s3);">[Ảnh không gian thật · Cơ sở Cầu Diễn]</div>
    <p style="font-size:.83rem;color:var(--ink-3);">📍 Vinhomes Gardenia, Cầu Diễn, HN<br>⏰ T2–T6: 8h–17h · T7: 8h–12h<br>📱 {P}</p>
  </div>
</div>
<div style="margin-top:var(--s6);background:var(--pale);border:1px solid var(--cream-2);border-radius:var(--r-xl);padding:var(--s5);" class="sr d2">
  <div class="eyebrow" style="margin-bottom:var(--s3);">Không gian được thiết kế để</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s3);">
    {''.join(f'<div style="display:flex;gap:8px;align-items:flex-start;"><span style="color:var(--sage);font-size:1rem;flex-shrink:0;">✓</span><span style="font-size:.84rem;color:var(--ink-2);">{t}</span></div>'
          for t in ["Người bệnh cảm thấy được chú ý — không phải một số trong hàng đợi",
                    "Không ồn ào, không gấp gáp — mỗi buổi khám được phân bổ đủ thời gian",
                    "Đủ yên tĩnh để kể chuyện — và để nghe giải thích",
                    "Không giống phòng khám Tây y lạnh — cũng không giống spa thương mại",
                    "Mang lại cảm giác như đang được chăm sóc thực sự",
                    "Ảnh thật của không gian — không qua chỉnh sửa phóng đại"])}
  </div>
</div>
<div style="margin-top:var(--s4);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
  <a href="{lh_href}" class="btn btn-secondary">Xem địa chỉ chi tiết →</a>
  <a href="{ban_do_href}" class="btn btn-ghost">Bản đồ đường đi →</a>
</div>
</div></section>'''

# ══ 09: NGUYÊN TẮC HÀNH NGHỀ ══════════════════════════
@register("about_nguyen_tac")
def c(from_file):
    dkl_href = rel_path(from_file, "about_dieu_khong_lam")
    triet_ly_href = rel_path(from_file, "about_triet_ly")
    nts = [
        ("1","Biện chứng trước kê đơn — bất biến",
         "Không có đơn thuốc nào được kê tại Tâm Đạo mà chưa có tứ chẩn đủ 4 pháp. Kết luận sớm là thiếu tôn trọng người bệnh — nguyên tắc không thể thỏa hiệp, dù người bệnh có sốt ruột đến đâu.",
         "Đôi khi buổi khám đầu tiên chưa kê được đơn vì cần thêm thông tin. Điều đó là đúng — không phải vấn đề."),
        ("2","Giải thích cơ chế — bắt buộc",
         "Người bệnh có quyền biết tại sao cơ thể họ đang phản ứng như vậy. Không chỉ \"bị gì\" — mà \"tại sao cơ thể lại như vậy và cơ chế YHCT nhìn điều đó thế nào\".",
         "Giải thích cơ chế không phải dịch vụ thêm. Đó là một phần bắt buộc của mỗi buổi khám."),
        ("3","Không hứa điều không chắc",
         "Tâm Đạo không hứa chữa khỏi. Không hứa kết quả trong X tuần nếu chưa khám và chưa biết thể bệnh. Câu trả lời trung thực là: phụ thuộc vào thể bệnh và sự kiên trì của người bệnh.",
         "Đôi khi câu trả lời đó làm người bệnh rời đi — và điều đó là chấp nhận được."),
        ("4","Không dùng nỗi sợ",
         "Không viết nội dung kiểu \"càng để lâu càng nguy hiểm\". Không dùng ngôn ngữ hù dọa trong tư vấn. Không dùng nỗi lo của người bệnh như công cụ để thúc ép quyết định.",
         "Người bệnh ra quyết định khi họ đã hiểu đủ — không phải khi họ đang sợ."),
        ("5","Không phủ nhận Tây y",
         "YHCT và Tây y nhìn cơ thể từ hai góc khác nhau — người bệnh có thể hưởng lợi từ cả hai khi phối hợp đúng cách. Khi phù hợp, Thu Phong sẽ gợi ý phối hợp. Khi cần chuyển tuyến, sẽ nói thẳng.",
         "Không viết nội dung đối đầu hay hạ thấp Tây y."),
        ("6","Không tạo phụ thuộc giả tạo",
         "Mục tiêu điều trị tại Tâm Đạo là người bệnh tự chủ được với sức khỏe của mình — không phải phụ thuộc mãi vào phòng khám.",
         "Người bệnh phải ra về sau mỗi buổi khám với hiểu biết nhiều hơn về cơ thể mình. Không phải chỉ với đơn thuốc."),
    ]
    items = ""
    for num, title, explain, note in nts:
        items += f'''<div style="display:grid;grid-template-columns:56px 1fr;border-bottom:1px solid var(--cream-2);">
  <div style="background:var(--ink);display:flex;align-items:center;justify-content:center;padding:var(--s4);">
    <span style="font-family:var(--f-serif);font-size:1.3rem;color:var(--gold);font-weight:300;">{num}</span>
  </div>
  <div style="padding:var(--s4) var(--s5);">
    <div style="font-family:var(--f-serif);font-size:1.02rem;color:var(--ink);margin-bottom:8px;">{title}</div>
    <p style="font-size:.83rem;color:var(--ink-3);line-height:1.65;margin-bottom:8px;">{explain}</p>
    <div style="font-size:.78rem;color:var(--ink-4);font-style:italic;border-left:2px solid var(--gold);padding-left:10px;">{note}</div>
  </div>
</div>'''
    return dark("Nguyên tắc hành nghề —", "những điều Tâm Đạo giữ bất biến",
        "Trang hiếm có trong ngành y tế. Không phải mọi phòng khám đều dám công khai nói điều họ không làm. Tâm Đạo chọn nói rõ — để đúng người tìm đến đúng nơi.") + \
    f'<section class="section section--white"><div class="wrap-md"><div style="border:1px solid var(--cream-2);border-radius:var(--r-xl);overflow:hidden;" class="sr d1">{items}</div><div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d2"><a href="{dkl_href}" class="btn btn-secondary">Điều Tâm Đạo không làm →</a><a href="{triet_ly_href}" class="btn btn-ghost">Triết lý thương hiệu →</a></div></div></section>'

# ══ 10: ĐIỀU KHÔNG LÀM ══════════════════════════════════
@register("about_dieu_khong_lam")
def c(from_file):
    nt_href = rel_path(from_file, "about_nguyen_tac")
    triet_ly_href = rel_path(from_file, "about_triet_ly")
    nhoms = [
        ("Về điều trị và lâm sàng", [
            ("Không kê đơn khi chưa biện chứng xong","Không có đơn thuốc nào được kê tại Tâm Đạo mà chưa có tứ chẩn đủ 4 pháp. Dù người bệnh có sốt ruột đến đâu."),
            ("Không điều trị theo công thức","Không có đơn thuốc \"mẫu\" cho mất ngủ, mệt mỏi, hay bất kỳ triệu chứng nào. Mỗi người được biện chứng riêng và nhận phác đồ riêng."),
            ("Không hứa điều không chắc","Không hứa chữa khỏi. Không hứa kết quả trong X tuần khi chưa khám và chưa biết thể bệnh."),
            ("Không bỏ rơi người bệnh sau khi kê đơn","Điều trị không kết thúc khi người bệnh cầm thuốc ra về. Đó là điểm bắt đầu mới."),
        ]),
        ("Về truyền thông và thương mại", [
            ("Không dùng nỗi sợ để bán","Không viết \"càng để lâu càng nguy hiểm\". Không hù dọa trong tư vấn. Không tạo áp lực quyết định."),
            ("Không phủ nhận Tây y","Không viết nội dung đối đầu hay hạ thấp Tây y. YHCT và YHHĐ bổ trợ nhau."),
            ("Không bịa testimonial","Không bịa ca bệnh, phản hồi người bệnh, trải nghiệm điều trị hay số liệu chuyên môn."),
            ("Không dùng ưu đãi giả tạo","Không có \"gói ưu đãi có hạn\". Không có \"đặt hôm nay kẻo hết chỗ\"."),
        ]),
        ("Về quyền của người bệnh", [
            ("Không ép đặt thêm dịch vụ","Người bệnh quyết định dịch vụ nào phù hợp — Tâm Đạo giải thích và đề xuất, không ép buộc."),
            ("Không tạo phụ thuộc giả tạo","Mục tiêu là người bệnh tự chủ được với sức khỏe — không phải gắn bó mãi với phòng khám."),
        ]),
    ]
    html = ""
    for group_title, items in nhoms:
        html += f'<div class="eyebrow" style="margin:var(--s5) 0 var(--s3);">{group_title}</div>'
        html += '<div style="background:var(--ink);border-radius:var(--r-lg);overflow:hidden;">'
        for title, desc in items:
            html += f'<div style="padding:var(--s4);border-bottom:1px solid rgba(239,231,212,.07);display:grid;grid-template-columns:auto 1fr;gap:var(--s3);align-items:flex-start;"><span style="color:var(--red-mid);font-size:.9rem;flex-shrink:0;margin-top:2px;">✗</span><div><div style="font-size:.87rem;font-weight:500;color:var(--cream);margin-bottom:5px;">{title}</div><p style="font-size:.8rem;color:rgba(239,231,212,.5);">{desc}</p></div></div>'
        html += '</div>'
    return dark("Điều Tâm Đạo không làm —", "ranh giới và chuẩn mực",
        "Biết điều gì không làm cũng quan trọng như biết điều gì nên làm. Đây là những ranh giới Tâm Đạo giữ — bất kể điều đó có dễ hay không.") + \
    f'<section class="section section--white"><div class="wrap-md"><div class="sr d1">{html}</div><div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d2"><a href="{nt_href}" class="btn btn-secondary">Xem nguyên tắc hành nghề →</a><a href="{triet_ly_href}" class="btn btn-ghost">Triết lý thương hiệu →</a></div></div></section>'

# ══ 11: VÌ SAO CHỌN ══════════════════════════════════════
@register("about_vi_sao_chon")
def c(from_file):
    quy_trinh_href = rel_path(from_file, "about_quy_trinh")
    diffs = [
        ("1","Lần đầu tiên được giải thích tại sao",
         "\"Lần đầu tiên trong nhiều năm, tôi ra khỏi phòng khám mà hiểu được tại sao cơ thể mình lại như vậy — không chỉ biết mình bị gì.\"",
         "Tại Tâm Đạo, giải thích cơ chế là bắt buộc trong mỗi buổi khám. Khi hiểu \"tại sao\", người bệnh biết mình cần làm gì, cần tránh gì, và tại sao phải kiên nhẫn."),
        ("2","Không bị vội — có đủ thời gian",
         "\"Buổi khám không bị vội. Thu Phong nghe tôi nói hết — không cắt lời, không liếc đồng hồ.\"",
         "Mỗi ca khám được phân bổ 45–60 phút lần đầu. Không xếp hàng kiểu phòng khám số đông. Đây là điều kiện tối thiểu để biện chứng đúng."),
        ("3","Có người theo dõi sau khám",
         "\"Không phải tự chăm sóc một mình. Có người theo dõi, có lịch tái khám, có thể nhắn hỏi giữa hai lần khám.\"",
         "Nhiều người từng trải qua cảm giác \"ra về với tờ đơn thuốc và không biết điều gì xảy ra tiếp theo\". Tại Tâm Đạo, điều trị không kết thúc khi người bệnh rời phòng khám."),
        ("4","Không bị ép mua thêm",
         "\"Không bị ép đặt gói, không bị tạo áp lực. Quyết định điều trị được đưa ra trong yên tĩnh.\"",
         "Không có \"gói ưu đãi có hạn\". Không có áp lực \"đặt hôm nay kẻo hết chỗ\". Người bệnh phù hợp tự quyết định khi họ đã hiểu đủ."),
        ("5","Dưỡng sinh cụ thể — không phải lời dặn chung",
         "\"Lần đầu tiên tôi có một bản dưỡng sinh thật sự của mình — không phải lời dặn chung chung cho tất cả.\"",
         "Dưỡng sinh tại Tâm Đạo được xây theo thể bệnh riêng: ăn gì, tránh gì, sinh hoạt như thế nào — cụ thể cho từng người, từng giai đoạn, từng mùa."),
    ]
    items = ''.join(f'<div style="padding:var(--s5);border-bottom:1px solid var(--cream-2);"><div style="display:flex;gap:var(--s4);align-items:flex-start;"><div style="width:40px;height:40px;border-radius:50%;background:var(--red);color:var(--white);font-family:var(--f-serif);font-size:1rem;display:flex;align-items:center;justify-content:center;flex-shrink:0;">{num}</div><div><div style="font-family:var(--f-serif);font-size:1.05rem;color:var(--ink);margin-bottom:8px;">{title}</div><blockquote style="font-style:italic;font-size:.83rem;color:var(--ink-4);border-left:2px solid var(--cream-3);padding-left:12px;margin-bottom:10px;">{quote}</blockquote><p style="font-size:.82rem;color:var(--ink-3);">{detail}</p></div></div></div>'
          for num, title, quote, detail in diffs)
    compare_rows = ''.join(f'<div style="display:grid;grid-template-columns:1fr 1fr;border-bottom:1px solid var(--cream-2);"><div style="padding:12px var(--s4);background:var(--red-lt);font-size:.81rem;color:var(--ink-3);border-right:1px solid var(--cream-2);">✗ {a}</div><div style="padding:12px var(--s4);background:var(--sage-lt);font-size:.81rem;color:var(--ink-2);">✓ {b}</div></div>'
          for a, b in [
              ("Kê đơn theo tên bệnh — cùng triệu chứng cùng đơn","Biện chứng riêng — cùng triệu chứng, khác thể bệnh, khác phác đồ"),
              ("Giải thích sơ qua hoặc không giải thích","Giải thích cơ chế là bắt buộc trong mỗi buổi khám"),
              ("\"Kê đơn xong, tái khám khi nào cần\"","Theo dõi định kỳ, hỗ trợ giữa các lần, điều chỉnh phác đồ"),
              ("Dặn dò chung \"ăn uống lành mạnh, ngủ đủ giấc\"","Dưỡng sinh 4 trụ cột cá nhân hóa theo thể bệnh và mùa"),
              ("Tư vấn = bán gói dịch vụ","Tư vấn = giúp người bệnh hiểu và quyết định phù hợp"),
          ])
    return dark("5 điều người bệnh nhận ra —", "khi hiểu cách Tâm Đạo làm",
        "Không phải ai cũng phù hợp với Tâm Đạo. Nhưng người phù hợp thường không cần tìm nơi khác sau khi hiểu cách chúng tôi làm.") + \
    f'''<section class="section section--white"><div class="wrap-md">
<div style="border:1px solid var(--cream-2);border-radius:var(--r-xl);overflow:hidden;" class="sr d1">{items}</div>
<div style="margin-top:var(--s6);" class="sr d2">
  <div class="eyebrow" style="margin-bottom:var(--s3);">So sánh với thị trường</div>
  <div style="border:1px solid var(--cream-2);border-radius:var(--r-md);overflow:hidden;">
    <div style="display:grid;grid-template-columns:1fr 1fr;"><div style="padding:10px var(--s4);background:var(--red-lt);font-size:.72rem;font-weight:600;color:var(--red-mid);text-transform:uppercase;letter-spacing:.06em;border-right:1px solid var(--cream-2);">Thường gặp ở nhiều nơi</div><div style="padding:10px var(--s4);background:var(--sage-lt);font-size:.72rem;font-weight:600;color:var(--sage);text-transform:uppercase;letter-spacing:.06em;">Tại Tâm Đạo</div></div>
    {compare_rows}
  </div>
</div>
<div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
  <a href="{quy_trinh_href}" class="btn btn-secondary">Xem quy trình khám →</a>
  <a href="{Z}" class="btn btn-ghost" target="_blank">Trao đổi trước qua Zalo →</a>
</div>
</div></section>'''

# ══ 12: PHƯƠNG PHÁP ══════════════════════════════════════
@register("about_phuong_phap")
def c(from_file):
    quy_trinh_href = rel_path(from_file, "about_quy_trinh")
    dv_href = rel_path(from_file, "dv_hub")
    return dark("Phương pháp tiếp cận —", "biện chứng luận trị và 4 giai đoạn phục hồi",
        "Triệu chứng là tín hiệu. Cơ chế mới là câu trả lời. Thể bệnh mới là điểm bắt đầu điều trị.") + \
    f'''<section class="section section--white"><div class="wrap">
<div style="display:grid;grid-template-columns:1fr 340px;gap:var(--s8);align-items:start;">
  <div>
    <div class="eyebrow sr">Tại sao cùng triệu chứng cần điều trị khác nhau</div>
    <h2 class="section-title sr d1" style="margin:var(--s2) 0 var(--s4);">Triệu chứng không phải là toàn bộ bức tranh</h2>
    <div class="prose sr d2">
      <p>Trong Y học cổ truyền, triệu chứng là cái người bệnh cảm thấy — không phải là bệnh. Bệnh là cơ chế tạng phủ đang mất cân bằng và biểu hiện ra bề mặt. Điều trị triệu chứng mà không biết cơ chế — là giải quyết ngọn mà không chữa gốc.</p>
    </div>
    <div class="callout callout--sage sr d2" style="margin:var(--s4) 0;">
      <p><strong>Ví dụ thực tế: 3 người cùng mất ngủ.</strong><br>
      Người A: lo âu căng thẳng kéo dài → <em>Can khí uất kết</em> → cần sơ Can an thần.<br>
      Người B: lao tâm trí nhiều năm, người mệt mỏi sâu → <em>Tâm Thận bất giao</em> → cần dưỡng Tâm bổ Thận.<br>
      Người C: ăn uống thất thường, đầy bụng, khó ngủ → <em>Đàm nhiệt nhiễu Tâm</em> → cần hóa đàm thanh nhiệt.<br>
      <strong>Ba phác đồ. Ba bộ dưỡng sinh. Ba kết quả hoàn toàn khác nhau.</strong></p>
    </div>
    <div class="eyebrow sr" style="margin-top:var(--s6);margin-bottom:var(--s3);">Hành trình từ triệu chứng đến phác đồ</div>
    <div style="border:1px solid var(--cream-2);border-radius:var(--r-lg);overflow:hidden;" class="sr d2">
      {''.join(f'<div style="display:grid;grid-template-columns:160px 1fr;border-bottom:1px solid var(--cream-2);"><div style="padding:var(--s3) var(--s4);background:var(--pale);font-size:.8rem;font-weight:500;color:var(--ink-2);">{step}</div><div style="padding:var(--s3) var(--s4);font-size:.81rem;color:var(--ink-3);">{desc}</div></div>'
            for step, desc in [
                ("1. Lắng nghe toàn diện","Triệu chứng, lối sống, tâm lý, tiền sử, những điều người bệnh tự nhận ra"),
                ("2. Tứ chẩn đủ 4 pháp","Vọng (quan sát); Văn (nghe/ngửi); Vấn (hỏi 10 nhóm); Thiết (bắt mạch 3 bộ)"),
                ("3. Phân tích 3 tầng","Bát cương → Tạng phủ → Khí huyết tân dịch — xác định thể bệnh chính xác"),
                ("4. Xây phác đồ cá nhân","Thuốc + trị liệu + dưỡng sinh — từng phần được giải thích riêng"),
                ("5. Theo dõi và điều chỉnh","Cơ thể thay đổi → phác đồ thay đổi → dưỡng sinh cập nhật theo mùa"),
            ])}
    </div>
    <div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
      <a href="{quy_trinh_href}" class="btn btn-secondary">Xem quy trình khám →</a>
      <a href="{dv_href}" class="btn btn-ghost">Các vấn đề Tâm Đạo hỗ trợ →</a>
    </div>
  </div>
  <div class="sr d2">
    <div class="card" style="margin-bottom:var(--s4);">
      <div class="eyebrow" style="margin-bottom:var(--s3);">4 giai đoạn điều trị</div>
      <div style="display:flex;flex-direction:column;gap:0;">
        {''.join(f'<div style="padding:var(--s3) 0;border-bottom:1px solid var(--cream-2);"><div style="display:flex;gap:8px;align-items:center;margin-bottom:4px;"><span style="font-size:.65rem;font-weight:700;color:var(--white);background:var(--red);padding:2px 8px;border-radius:10px;letter-spacing:.04em;">{phase}</span><span style="font-family:var(--f-serif);font-size:.88rem;color:var(--ink-2);">{zh}</span></div><p style="font-size:.79rem;color:var(--ink-4);">{desc}</p></div>'
              for phase, zh, desc in [
                  ("Khởi Nguyên","探本溯源","Tứ chẩn đầy đủ, biện chứng, xác định thể bệnh. Có thể cải thiện chỉ bằng dưỡng sinh."),
                  ("An Căn","安根固本","Ổn định và làm sạch nền — chuẩn bị cho điều trị gốc. 2–4 tuần tùy thể trạng."),
                  ("Phục Gốc","復根治本","Điều trị gốc rễ: Tỳ Vị suy, Can khí uất, Thận khí hao. 1–3 tháng."),
                  ("Hồi Nguyên","回歸自然","Củng cố nền, xây dưỡng sinh lâu dài, phòng tái phát. Linh hoạt theo tiến triển."),
              ])}
      </div>
    </div>
    <div class="card">
      <div class="eyebrow" style="margin-bottom:var(--s3);">Vai trò từng yếu tố</div>
      {''.join(f'<div style="padding:8px 0;border-bottom:1px solid var(--cream-2);"><div style="font-size:.82rem;font-weight:600;color:var(--ink);margin-bottom:4px;">{t}</div><p style="font-size:.78rem;color:var(--ink-4);">{d}</p></div>'
            for t, d in [
                ("Thuốc YHCT","Tác động vào cơ chế thể bệnh — không chỉ cắt triệu chứng. Thuốc thang hoặc bột tinh chế theo phác đồ cá nhân."),
                ("Châm cứu & Trị liệu","Thông kinh lạc, hỗ trợ tạng phủ, giảm ứ trệ. Đặc biệt hiệu quả với đau nhức, stress và mệt mỏi sâu."),
                ("Dưỡng sinh 4 trụ","Ăn–Ngủ–Vận động–Cảm xúc. Không có dưỡng sinh đúng thể bệnh, thuốc không giữ được kết quả dài hạn."),
                ("Theo dõi liên tục","Phác đồ không cứng nhắc. Cơ thể phản ứng — phác đồ điều chỉnh."),
            ])}
    </div>
  </div>
</div>
</div></section>'''

# ══ 13: QUY TRÌNH ════════════════════════════════════════
@register("about_quy_trinh")
def c(from_file):
    lh_href = rel_path(from_file, "lh_hub")
    lh_truoc_href = rel_path(from_file, "lh_truoc_khi_den")
    kg_href = rel_path(from_file, "about_khong_gian")
    faqs = [
        ("Buổi khám kéo dài bao lâu?","45–60 phút lần đầu; 20–30 phút tái khám. Thời gian đủ để lắng nghe và phân tích — không phải thủ tục vội vàng."),
        ("Cần chuẩn bị gì?","Không cần hồ sơ phức tạp. Nếu đang dùng thuốc Tây y, mang theo tên thuốc hoặc đơn. Có thể ghi chú sơ bộ triệu chứng để không quên."),
        ("Thuốc được bào chế thế nào?","Thuốc thang hoặc bột tinh chế theo phác đồ cá nhân — không phải thuốc đóng sẵn theo tên bệnh. Mỗi đơn có logic riêng."),
        ("Có thể khám online không?","Lộ trình C3 (Từ xa) hỗ trợ tư vấn và gửi thuốc từ xa — phù hợp người ở tỉnh hoặc bận không đến được."),
        ("Đang theo Tây y có điều trị song song được không?","Nhìn chung có thể — nhưng phải thông báo đầy đủ thuốc đang dùng. Thu Phong xem xét tổng thể và phối hợp khi phù hợp. Không tự ý dừng thuốc Tây y."),
        ("Chi phí tham khảo?","C1 Căn bản: 990k–1.5tr/tháng. C2 Tiêu chuẩn: 1.8tr–2.9tr/tháng. C3 Từ xa: 990k–1.8tr/tháng. Nhắn Zalo để được tư vấn lộ trình phù hợp."),
    ]
    chuan_steps = [
        ("Giai đoạn 1","Trước khi đến","Đặt lịch qua Zalo (0969.568.886) hoặc hotline — phản hồi trong giờ làm việc. Được hỏi sơ bộ tình trạng để sắp xếp thời gian phù hợp. Không cần chuẩn bị hồ sơ phức tạp — chỉ cần đến đúng giờ. Nếu đang dùng thuốc Tây y: mang theo tên thuốc để thông tin đầy đủ."),
        ("Giai đoạn 2","Đón tiếp và thu thập thông tin","Lễ tân đón tiếp — điểm đầu tiên trong hành trình được lắng nghe. Điền bảng thông tin: triệu chứng chính, tiền sử, lối sống, điều đang lo lắng. Môi trường được thiết kế để bớt căng thẳng trước khi gặp bác sĩ."),
        ("Giai đoạn 3","Thăm khám và biện chứng","Thu Phong lắng nghe toàn diện. Không vội vàng. Tứ chẩn: Vọng (sắc mặt, lưỡi, da) — Văn (giọng nói, nhịp thở) — Vấn (triệu chứng, tiêu hóa, giấc ngủ, mồ hôi, cảm xúc) — Thiết (bắt mạch 3 bộ Thốn–Quan–Xích cả hai tay). Không kết luận khi chưa đủ tứ chẩn."),
        ("Giai đoạn 4","Đề xuất phác đồ và bắt đầu","Giải thích thể bệnh: đây là gì, tại sao cơ thể người bệnh đang như vậy. Đề xuất phác đồ: thuốc + trị liệu (nếu cần) + dưỡng sinh cá nhân hóa. Giải thích từng phần. Người bệnh có quyền hỏi thêm, không đồng ý, đề nghị điều chỉnh."),
        ("Giai đoạn 5","Theo dõi và điều chỉnh","Lịch theo dõi: 2 lần/tháng (C2) hoặc 1 lần/tháng (C1). Hỗ trợ giữa các lần khám qua Zalo — hỏi nhanh không cần chờ lịch. Phác đồ điều chỉnh theo tiến triển thực tế — không cứng nhắc theo kế hoạch ban đầu."),
    ]
    steps_html = ""
    for gd, title, desc in chuan_steps:
        steps_html += f'<div style="display:grid;grid-template-columns:120px 1fr;border-bottom:1px solid var(--cream-2);"><div style="background:var(--ink);padding:var(--s4);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;"><span style="font-size:.6rem;color:rgba(184,135,42,.5);font-weight:600;letter-spacing:.06em;text-transform:uppercase;margin-bottom:4px;">{gd}</span><span style="font-family:var(--f-serif);font-size:.85rem;color:var(--cream);">{title}</span></div><div style="padding:var(--s4) var(--s5);font-size:.82rem;color:var(--ink-3);line-height:1.7;">{desc}</div></div>'
    return dark("Quy trình khám và đồng hành —", "5 giai đoạn từ đón tiếp đến đồng hành",
        "Buổi khám tại Tâm Đạo bắt đầu từ lắng nghe — không phải từ bảng triệu chứng. Trang này giải thích toàn bộ 5 giai đoạn — không giữ gì bí ẩn.") + \
    f'''<section class="section section--white"><div class="wrap">
<div style="display:grid;grid-template-columns:1fr 320px;gap:var(--s8);align-items:start;">
  <div>
    <div style="border:1px solid var(--cream-2);border-radius:var(--r-xl);overflow:hidden;" class="sr d1">{steps_html}</div>
    <div style="margin-top:var(--s6);" class="sr d2">
      <div class="eyebrow" style="margin-bottom:var(--s4);">Câu hỏi thực tế thường gặp</div>
      {faq_block(faqs)}
    </div>
    <div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3">
      <a href="{lh_href}" class="btn btn-secondary">Trao đổi trước qua Zalo →</a>
      <a href="{lh_truoc_href}" class="btn btn-ghost">Trước khi đến khám →</a>
      <a href="{kg_href}" class="btn btn-ghost">Xem không gian →</a>
    </div>
  </div>
  <div class="sr d2">
    <div class="card" style="background:var(--ink);">
      <div style="font-size:.72rem;color:rgba(184,135,42,.6);font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin-bottom:12px;">Bắt đầu từ Zalo</div>
      <p style="font-size:.83rem;color:rgba(239,231,212,.6);margin-bottom:var(--s4);">Nhắn Zalo mô tả ngắn tình trạng.<br>Đội ngũ định hướng sơ bộ không áp lực.<br>Phản hồi trong giờ làm việc.</p>
      <a href="{Z}" class="btn btn-ink-inv" style="width:100%;justify-content:center;" target="_blank">📱 Nhắn Zalo {P}</a>
    </div>
    <div class="card" style="margin-top:var(--s4);">
      <div class="eyebrow" style="margin-bottom:var(--s3);">Trong buổi khám, Thu Phong</div>
      {''.join(f'<div style="display:flex;gap:8px;align-items:flex-start;padding:8px 0;border-bottom:1px solid var(--cream-2);"><span style="color:var(--sage);font-size:.9rem;flex-shrink:0;">✓</span><span style="font-size:.8rem;color:var(--ink-3);">{t}</span></div>'
            for t in ["Không ngắt lời khi người bệnh đang kể","Giải thích cơ chế ngay trong quá trình khám","Không kết luận khi chưa đủ tứ chẩn","Để người bệnh hỏi thêm và không đồng ý","Xây phác đồ cùng nhau — không áp đặt"])}
    </div>
  </div>
</div>
</div></section>'''

# ══ 14: FAQ ══════════════════════════════════════════════
@register("about_faq")
def c(from_file):
    lh_href = rel_path(from_file, "lh_hub")
    faqs_grouped = [
        ("Về Tâm Đạo Y Quán", [
            ("Tâm Đạo Y Quán là gì và dành cho ai?","Là phòng khám YHCT chuyên sâu tại Hà Nội, hoạt động theo mô hình điều trị cá nhân hóa. Phù hợp với người có vấn đề mạn tính chưa giải quyết được, muốn hiểu cơ thể và cần lộ trình có theo dõi thật sự."),
            ("Có phải ai đến cũng dùng thuốc không?","Không nhất thiết. Phụ thuộc vào kết quả biện chứng. Một số người phù hợp với điều chỉnh dưỡng sinh trước. Một số cần trị liệu không dùng thuốc. Một số cần thuốc thang."),
            ("Có mấy cơ sở và ở đâu?","Hai cơ sở tại Hà Nội: Trần Quốc Hoàn – Cầu Giấy và Vinhomes Gardenia – Cầu Diễn."),
        ]),
        ("Về quy trình khám", [
            ("Buổi khám đầu tiên kéo dài bao lâu?","45–60 phút. Thời gian đủ để lắng nghe và phân tích — không phải thủ tục vội vàng. Buổi tái khám thường 20–30 phút."),
            ("Cần chuẩn bị gì trước khi đến?","Không cần hồ sơ phức tạp. Nếu đang dùng thuốc Tây y, mang theo tên thuốc hoặc đơn. Có thể ghi chú sơ bộ triệu chứng."),
            ("Thuốc được bào chế như thế nào?","Thuốc thang hoặc bột tinh chế theo phác đồ cá nhân — không phải thuốc đóng sẵn theo tên bệnh. Mỗi đơn có logic riêng, Thu Phong xem xét trực tiếp."),
            ("Có thể khám online không?","Lộ trình C3 (Từ xa) hỗ trợ tư vấn và gửi thuốc từ xa — phù hợp người ở tỉnh hoặc Việt kiều."),
        ]),
        ("Về điều trị và lộ trình", [
            ("Cần điều trị bao lâu?","Phụ thuộc vào thể bệnh và mức độ. Các vấn đề mạn tính thường cần 2–4 tháng để thấy cải thiện bền. Thu Phong sẽ ước tính sau buổi khám đầu."),
            ("Sau khám có ai theo dõi không?","Có. Mỗi lộ trình có lịch theo dõi định kỳ và hỗ trợ qua Zalo giữa các lần khám. Phác đồ được điều chỉnh theo tiến triển thực tế."),
            ("Đang theo Tây y có điều trị YHCT song song không?","Nhìn chung có thể — nhưng phải thông báo đầy đủ thuốc đang dùng. Thu Phong xem xét tổng thể và phối hợp khi phù hợp. Không tự ý dừng thuốc Tây y đang dùng."),
            ("Chi phí tham khảo?","C1 Căn bản: 990k–1.5tr/tháng. C2 Tiêu chuẩn: 1.8tr–2.9tr/tháng. C3 Từ xa: 990k–1.8tr/tháng. Nhắn Zalo để được tư vấn lộ trình phù hợp."),
        ]),
        ("Về Thu Phong và đội ngũ", [
            ("Thu Phong có trực tiếp khám không?","Có. Thu Phong trực tiếp khám hoặc giám sát ca bệnh. Mọi phác đồ điều trị đều qua sự xem xét của Thu Phong."),
            ("Nếu cần hỏi giữa các lần khám thì liên hệ ai?",f"Nhắn qua Zalo ({P}) — đội ngũ CSKH tiếp nhận và chuyển đến người phụ trách ca."),
            ("Người nhà có thể hỏi thay không?","Có. Tâm Đạo hỗ trợ người nhà hiểu tình trạng và chuẩn bị đi cùng. Xem trang Đồng hành cùng gia đình để biết thêm."),
        ]),
    ]
    faq_html = ""
    for group, items in faqs_grouped:
        faq_html += f'<div class="eyebrow" style="margin:var(--s5) 0 var(--s3);">{group}</div>{faq_block(items)}'
    return dark("Câu hỏi thường gặp —", "câu trả lời thẳng thắn",
        "Những câu hỏi phổ biến nhất từ người đang cân nhắc đến Tâm Đạo — câu trả lời thẳng, không vòng vo.") + \
    f'<section class="section section--white"><div class="wrap-md"><div class="sr d1">{faq_html}</div><div style="margin-top:var(--s5);text-align:center;" class="sr d2"><p style="font-size:.9rem;color:var(--ink-3);margin-bottom:var(--s3);">Còn câu hỏi khác? Nhắn Zalo — đội ngũ trả lời trong giờ làm việc.</p><a href="{lh_href}" class="btn btn-secondary">Liên hệ & Đặt lịch →</a></div></div></section>'

# ══ 15: CỘNG ĐỒNG ════════════════════════════════════════
@register("about_cong_dong")
def c(from_file):
    dv_wellness_href = rel_path(from_file, "dv_wellness")
    tn_href = rel_path(from_file, "tn_hub")
    return dark("Cộng đồng Tâm Đạo Y Quán —", "không gian dưỡng sinh và đồng hành lâu dài",
        "Không phải ai cũng cần điều trị mãi. Nhưng ai cũng cần nơi để tiếp tục nuôi dưỡng.") + \
    f'''<section class="section section--white"><div class="wrap">
<div class="prose sr d1" style="max-width:680px;margin:0 auto;text-align:center;">
  <p>Nhiều người hoàn thành lộ trình điều trị và cảm thấy tốt hơn rõ rệt. Nhưng sau đó, không có nơi để duy trì — không biết mùa này nên ăn gì, sinh hoạt như thế nào. Dần dần, những thói quen cũ quay lại.</p>
  <p><strong>Cộng đồng Tâm Đạo tồn tại để điều đó không xảy ra.</strong></p>
</div>
<div style="background:var(--pale);border:1px solid var(--cream-2);border-radius:var(--r-xl);padding:var(--s6) var(--s7);margin-top:var(--s6);" class="sr d1">
  <div class="eyebrow" style="margin-bottom:var(--s4);">Tâm Đạo Wellness Circle M2 — {BRAND["name"]}</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s5);">
    <div>
      <h3 style="font-family:var(--f-serif);font-size:1.1rem;font-weight:400;color:var(--ink);margin-bottom:var(--s3);">Mỗi tháng bao gồm</h3>
      {''.join(f'<div style="display:flex;gap:8px;align-items:flex-start;margin-bottom:10px;"><span style="color:var(--sage);font-size:.9rem;flex-shrink:0;margin-top:2px;">✓</span><span style="font-size:.83rem;color:var(--ink-2);">{t}</span></div>'
            for t in ["Cẩm nang dưỡng sinh theo mùa — gửi đầu mỗi tháng: ăn gì, tránh gì, sinh hoạt ra sao",
                      "Buổi chia sẻ nhóm trực tuyến với Thu Phong — 60–90 phút, có Q&A",
                      "Thư viện video và âm thanh dưỡng sinh: thở, bấm huyệt tại nhà, khí công đơn giản",
                      "Nhóm Zalo Circle riêng — hỏi đáp thực hành hàng ngày",
                      "Ưu tiên đặt lịch và giảm phí khi cần lên lộ trình điều trị"])}
    </div>
    <div>
      <h3 style="font-family:var(--f-serif);font-size:1.1rem;font-weight:400;color:var(--ink);margin-bottom:var(--s3);">Phù hợp với ai</h3>
      {''.join(f'<div style="display:flex;gap:8px;align-items:flex-start;margin-bottom:10px;"><span style="color:var(--sage);font-size:.9rem;flex-shrink:0;margin-top:2px;">✓</span><span style="font-size:.83rem;color:var(--ink-2);">{t}</span></div>'
            for t in ["Đã hoàn thành lộ trình điều trị và muốn duy trì kết quả",
                      "Chưa có vấn đề bệnh lý cụ thể nhưng muốn sống chủ động với sức khỏe",
                      "Muốn học cách ăn uống và sinh hoạt đúng thể trạng",
                      "Cần cộng đồng cùng hướng để duy trì thói quen lành mạnh"])}
      <div class="callout callout--sage" style="margin-top:var(--s3);"><p style="font-size:.78rem;">Nếu đang có triệu chứng cần điều trị tích cực — nên bắt đầu từ lộ trình C1 hoặc C2 trước, tham gia cộng đồng sau.</p></div>
    </div>
  </div>
  <div style="margin-top:var(--s5);border-top:1px solid var(--cream-2);padding-top:var(--s4);display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:var(--s3);">
    <div><div class="eyebrow" style="margin-bottom:4px;">Phí thành viên</div><p style="font-size:.9rem;color:var(--ink-2);">M1 Duy trì – <strong>390k/tháng</strong> &nbsp;|&nbsp; M2 Wellness Circle – <strong>790k/tháng</strong></p></div>
    <div style="display:flex;gap:10px;flex-wrap:wrap;">
      <a href="{dv_wellness_href}" class="btn btn-secondary">Xem chi tiết Wellness Circle →</a>
      <a href="{Z}" class="btn btn-ghost" target="_blank">Nhắn Zalo tham gia</a>
    </div>
  </div>
</div>
<div style="margin-top:var(--s6);" class="sr d2">
  <div class="eyebrow" style="margin-bottom:var(--s4);">Các hoạt động cộng đồng</div>
  <div class="hub-grid">
    {''.join(f'<div class="card card--cream"><div style="font-size:1.5rem;margin-bottom:var(--s2);">{icon}</div><div class="card-title">{t}</div><p class="card-desc">{d}</p></div>'
          for icon, t, d in [
              ("🌿","Workshop dưỡng sinh theo mùa","Vài lần trong năm — hướng dẫn thực hành dưỡng sinh theo đúng nhịp mùa YHCT. Thành viên Circle được ưu tiên đăng ký trước."),
              ("💬","Nhóm chia sẻ thực hành","Không phải nhóm bán hàng. Thành viên chia sẻ trải nghiệm thực hành dưỡng sinh — nhắc nhau, học cùng nhau, giữ nhịp cùng nhau."),
              ("🌾","Tham quan vườn thuốc","Một số buổi có hoạt động trực tiếp: tham quan vườn dược liệu, học nấu ăn theo YHCT — mang kiến thức vào thực tế cuộc sống."),
          ])}
  </div>
</div>
<div style="margin-top:var(--s5);"><a href="{tn_href}" class="btn btn-ghost">Xem tài nguyên miễn phí →</a></div>
</div></section>'''

# ══ 16: ĐỒNG HÀNH GIA ĐÌNH ══════════════════════════════
@register("about_gia_dinh")
def c(from_file):
    quy_trinh_href = rel_path(from_file, "about_quy_trinh")
    ht_hoi_thay_href = rel_path(from_file, "ht_hoi_thay")
    return dark("Đồng hành cùng gia đình —", "chăm sóc sức khỏe trọn vẹn",
        "Sức khỏe không phải chuyện cá nhân. Lối sống, giấc ngủ, ăn uống của cả gia đình ảnh hưởng lẫn nhau.") + \
    f'''<section class="section section--white"><div class="wrap-md">
<div class="prose sr d1">
  <p>Nhiều người đến Tâm Đạo không phải vì bản thân mà vì muốn hỏi cho người thân — cha mẹ cao tuổi mệt mỏi mãi không rõ nguyên nhân, con nhỏ ăn kém ngủ không ngon, hoặc bạn đời đang chịu đựng stress kéo dài mà không chịu đi khám. Tâm Đạo hỗ trợ cả những tình huống đó.</p>
</div>
<div class="hub-grid hub-grid--2 sr d1" style="margin-top:var(--s5);">
  {''.join(f'<div class="card card--cream"><div style="font-size:1.5rem;margin-bottom:var(--s2);">{icon}</div><div class="card-title">{t}</div><p class="card-desc">{d}</p></div>'
        for icon, t, d in [
            ("🤝","Hỗ trợ người nhà hỏi thay","Mô tả tình trạng người thân, nhận định hướng sơ bộ và biết khi nào nên đưa đến khám."),
            ("👨‍👩‍👧","Đi cùng khi khám","Người nhà có thể ở lại trong buổi khám nếu người bệnh muốn có người đồng hành."),
            ("🌿","Dưỡng sinh gia đình","Sau khi xác định thể trạng từng người — xây dưỡng sinh phù hợp cho cả gia đình."),
            ("💬","Hỗ trợ tiếp tục tại nhà","Hướng dẫn người nhà cách theo dõi và hỗ trợ người bệnh thực hiện phác đồ tại nhà."),
        ])}
</div>
<div style="margin-top:var(--s5);display:flex;gap:10px;flex-wrap:wrap;" class="sr d2">
  <a href="{ht_hoi_thay_href}" class="btn btn-secondary">Tôi đang hỏi thay người thân →</a>
  <a href="{quy_trinh_href}" class="btn btn-ghost">Xem quy trình khám →</a>
</div>
</div></section>'''

# ══ 17: THƯ VIỆN SỐNG KHỎE ══════════════════════════════
@register("about_thu_vien")
def c(from_file):
    cn_href = rel_path(from_file, "cn_hub")
    cn_theo_mua_href = rel_path(from_file, "cn_theo_mua")
    cn_hieu_href = rel_path(from_file, "cn_hieu_co_the")
    cn_tai_ve_href = rel_path(from_file, "cn_tai_ve")
    ht_quiz_href = rel_path(from_file, "ht_quiz")
    return dark("Thư viện sống khỏe —", "dưỡng sinh theo mùa và thể trạng",
        "Không theo trend. Không giật tít. Chỉ là những điều Thu Phong và đội ngũ tin là đúng — và muốn nhiều người biết hơn.") + \
    f'''<section class="section section--white"><div class="wrap">
<div class="hub-grid sr d1">
  {''.join(f'<a href="{href}" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.6rem;margin-bottom:var(--s3);">{icon}</div><div class="card-title">{t}</div><p class="card-desc">{d}</p><div class="card-link">Khám phá →</div></a>'
        for href, icon, t, d in [
            (cn_theo_mua_href,"🍂","Dưỡng sinh theo 4 mùa","Mỗi mùa có đặc tính âm dương khác nhau. Hướng dẫn thực hành cụ thể: ăn gì mùa này, vận động ra sao, sinh hoạt theo nhịp nào."),
            (cn_hieu_href,"🫀","Hiểu cơ thể qua tạng phủ","Series giải thích đơn giản về 5 tạng: Tâm, Can, Tỳ, Phế, Thận — và cách mỗi tạng ảnh hưởng đến cuộc sống hàng ngày."),
            (cn_href,"📚","Cẩm nang theo vấn đề","Mất ngủ, mệt mỏi, tiêu hóa, stress, đau nhức, phụ nữ trung niên — cẩm nang chi tiết theo từng nhóm."),
            (cn_tai_ve_href,"📗","Cẩm nang PDF miễn phí","6 cẩm nang tải về không cần đăng ký — theo 6 vấn đề sức khỏe phổ biến nhất tại Tâm Đạo."),
            (ht_quiz_href,"🎯","Quiz tự soi thể trạng","12 câu · 5 phút · gợi ý hướng đọc phù hợp. Không phải chẩn đoán — là bước đầu để hiểu cơ thể mình."),
        ])}
</div>
<div style="background:var(--pale);border:1px solid var(--cream-2);border-radius:var(--r-md);padding:var(--s4);margin-top:var(--s5);" class="sr d2">
  <p style="font-size:.82rem;color:var(--ink-4);text-align:center;font-style:italic;">Mọi nội dung được Thu Phong duyệt hoặc trực tiếp viết. Không có nội dung chưa được kiểm chứng. Nội dung y tế công khai luôn mang tính tham khảo, không thay thế khám lâm sàng.</p>
</div>
</div></section>'''
