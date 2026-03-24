"""content_cam_nang.py — Cụm Cẩm Nang (38 trang)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_site import register, rel_path, build_hero, build_soft_cta, build_author_box
from content_shared import *
from site_config import BRAND

def cn_cta(from_file):
    return build_soft_cta(from_file,[("bl_hub","🔬","Hiểu bệnh","Góc nhìn y tế sâu hơn"),
                                      ("cn_bat_dau","🌉","Bước tiếp","Từ kiến thức sang hành động"),
                                      ("ht_quiz","🎯","Quiz","Tự soi thể trạng miễn phí")])

def cn_hero(h1,em,sub): return build_hero(h1,em,sub,eyebrow="Cẩm nang YHCT & Dưỡng sinh",dark=False)
def art_wrap(body, from_file, author=True):
    ab = f'<div style="margin-top:var(--s5);">{build_author_box(from_file)}</div>' if author else ''
    return f'<section class="section section--white"><div class="wrap-md">{body}{ab}</div></section>'

@register("cn_hub")
def c(from_file):
    cats = [("cn_van_de","🔍","Theo vấn đề sức khỏe","Mất ngủ · tiêu hóa · mệt mỏi · stress · đau nhức · phụ nữ","Chọn vấn đề"),
            ("cn_duong_sinh","🌱","Dưỡng sinh 4 trụ cột","Ăn–Ngủ–Vận động–Cảm xúc cá nhân hóa theo thể trạng","Xem dưỡng sinh"),
            ("cn_theo_mua","🍂","Theo mùa","Xuân–Hạ–Thu–Đông — sống theo nhịp thiên nhiên","Xem theo mùa"),
            ("cn_hieu_co_the","🫀","Hiểu cơ thể YHCT","Tạng phủ · Khí huyết · Âm dương — giải thích đơn giản","Tìm hiểu"),
            ("cn_theo_nhom","👥","Theo nhóm người","Phụ nữ 35–50 · Nam công sở · Người nhà hỏi thay","Xem theo nhóm"),
            ("cn_tai_ve","📗","Cẩm nang tải về","6 cẩm nang PDF miễn phí không cần đăng ký email","Tải về")]
    cards = "".join(hub_card(rel_path(from_file,k),icon,t,d,lt) for k,icon,t,d,lt in cats)
    return f'''{build_hero("Hiểu cơ thể —","trước khi cần điều trị","Từ cơ chế tạng phủ đến dưỡng sinh theo mùa — thư viện tri thức để sống đúng hơn với cơ thể mình.",eyebrow="Cẩm nang YHCT & Dưỡng sinh",dark=True)}
<section class="section section--cream"><div class="wrap">
  <div class="section-header section-header--center"><div class="eyebrow sr">4 đường vào</div><h2 class="section-title sr d1">Bắt đầu từ điều bạn quan tâm</h2></div>
  <div class="hub-grid sr d1">{cards}</div>
</div></section>
<section class="section section--white"><div class="wrap-md">
  <div style="background:var(--ink);border-radius:var(--r-xl);padding:var(--s7) var(--s8);text-align:center;" class="sr">
    <div class="eyebrow eyebrow--pale" style="margin-bottom:8px;">Bước vào nhỏ nhất</div>
    <h2 style="font-family:var(--f-serif);font-size:clamp(1.3rem,2.5vw,1.9rem);font-weight:400;color:var(--cream);margin-bottom:var(--s3);">Chưa biết nên đọc gì trước?</h2>
    <p style="font-size:.88rem;color:rgba(239,231,212,.55);max-width:480px;margin:0 auto var(--s5);">12 câu · miễn phí · không cần email · kết quả gợi ý bài đọc phù hợp với thể trạng của bạn.</p>
    <a href="{rel_path(from_file,'ht_quiz')}" class="btn btn-secondary">Làm quiz tự soi (5 phút) →</a>
  </div>
</div></section>'''

@register("cn_van_de")
def c(from_file):
    vdes = [("cn_mat_ngu","🌙","Mất ngủ & Giấc ngủ","Cơ chế Tâm Thận bất giao, Can khí uất và 7 nguyên tắc ngủ yên"),
            ("cn_tieu_hoa","🍃","Tiêu hóa & Tỳ Vị","Tỳ Vị yếu biểu hiện thế nào và 7 nguyên tắc ăn đúng"),
            ("cn_met_moi","⚡","Mệt mỏi & Khí huyết","3 dạng mệt theo YHCT và cách phục hồi năng lượng"),
            ("cn_cang_thang","🌊","Căng thẳng & Lo âu","Can khí uất kết và 3 thực hành điều hòa cảm xúc"),
            ("cn_dau_nhuc","🦴","Đau nhức cơ xương khớp","Khí huyết ngưng trệ và dưỡng sinh hỗ trợ"),
            ("cn_phu_nu","💗","Phụ nữ trung niên","Thận âm hư và dưỡng sinh giai đoạn chuyển tiếp"),]
    cards = "".join(hub_card(rel_path(from_file,k),icon,t,d) for k,icon,t,d in vdes)
    return f'''{cn_hero("Cẩm nang theo vấn đề —","6 vấn đề sức khỏe phổ biến nhất","Chọn vấn đề gần nhất với bạn — đọc đúng thứ bạn cần ngay lúc này.")}
<section class="section section--white"><div class="wrap"><div class="hub-grid sr d1">{cards}</div></div></section>'''

# ── Hub mất ngủ + Pillar + 6 Clusters ─────────────────
@register("cn_mat_ngu")
def c(from_file):
    clusters = [("cn_mat_ngu_c1","Hay tỉnh lúc 1–3h sáng — nguyên nhân là gì?"),
                ("cn_mat_ngu_c2","Ngủ nhiều mơ — cơ thể đang thiếu gì?"),
                ("cn_mat_ngu_c3","Hồi hộp khó ngủ — Tâm khí hư hay thần kinh?"),
                ("cn_mat_ngu_c4","7 nguyên tắc ngủ yên hơn theo YHCT"),
                ("cn_mat_ngu_c5","Ăn tối muộn có hại giấc ngủ không?"),
                ("cn_mat_ngu_c6","Ngủ đủ giờ vẫn mệt sáng — tại sao?"),]
    links = "".join(f'<a href="{rel_path(from_file,k)}" style="display:flex;align-items:center;gap:10px;padding:13px 16px;background:var(--pale);border:1px solid var(--cream-2);border-radius:var(--r-sm);font-size:.84rem;color:var(--ink-2);text-decoration:none;">→ {t}</a>' for k,t in clusters)
    return f'''{cn_hero("Mất ngủ & giấc ngủ —","hub cẩm nang Tâm Đạo Y Quán","Hub tổng hợp: 4 thể mất ngủ YHCT, 6 bài cluster và các nguồn tham khảo.")}
<section class="section section--white"><div class="wrap">
  <div style="display:grid;grid-template-columns:1fr 300px;gap:var(--s7);">
    <div>
      <a href="{rel_path(from_file,'cn_mat_ngu_pillar')}" class="card" style="text-decoration:none;color:inherit;margin-bottom:var(--s4);display:block;border:2px solid var(--gold-pale);">
        <div class="eyebrow" style="margin-bottom:8px;">📌 Bài chuyên sâu · Đọc trước</div>
        <div class="card-title">Mất ngủ theo YHCT – 4 thể bệnh và cách điều trị đúng</div>
        <p class="card-desc">Tại sao cùng mất ngủ nhưng không ai cần điều trị giống nhau. 4 thể bệnh, cơ chế và phác đồ.</p>
        <div class="card-link">Đọc bài pillar →</div>
      </a>
      <div class="eyebrow" style="margin-bottom:var(--s3);">6 bài cluster</div>
      <div style="display:flex;flex-direction:column;gap:8px;">{links}</div>
    </div>
    <div>
      <div class="related-block">
        <div class="related-title">Liên kết</div>
        <div class="related-links">
          <a href="{rel_path(from_file,'bl_mat_ngu')}">→ Disease hub mất ngủ</a>
          <a href="{rel_path(from_file,'dv_mat_ngu')}">→ Dịch vụ hỗ trợ</a>
          <a href="{rel_path(from_file,'cn_tam_khi_hu')}">→ Tâm khí hư</a>
          <a href="{rel_path(from_file,'cn_can_khi_uat')}">→ Can khí uất kết</a>
        </div>
      </div>
    </div>
  </div>
</div></section>'''

def _art(key, h1, em, sub, body):
    def c(from_file):
        return f'''{cn_hero(h1, em, sub)}
{art_wrap(body, from_file)}'''
    register(key)(c)

# Pillar mất ngủ

def _build_7_rules():
    rules = [
        ("var(--red)", "white", "Ngủ trước 23h", "Giờ Can Mật (23h–3h) là 4 giờ vàng phục hồi — không bù được bằng ngủ muộn."),
        ("var(--gold)", "white", "Ăn tối nhẹ, trước 19h", "Bụng đầy làm Vị khí bốc lên, nhiệt lên đầu — Thần bất an."),
        ("var(--sage)", "white", "Thở bụng 5 phút trước ngủ", "Thở ra dài hơn thở vào. Kích hoạt TKTV phó giao cảm, Can khí lưu thông."),
        ("var(--ink-2)", "var(--cream)", "Tắt màn hình 30 phút trước ngủ", "Ánh sáng xanh + kích thích tâm lý làm Can khí bốc lên — khó an."),
        ("var(--cream-3)", "var(--ink-2)", "Phòng ngủ tối và mát", "Nhiệt giáng khi mát và tối — Thần an hơn."),
        ("var(--red-lt)", "var(--red)", "Không caffeine sau 14h", "Half-life 5–6h — uống 16h còn một nửa trong máu lúc 21–22h."),
        ("var(--sage-lt)", "var(--sage)", "Giờ ngủ đều đặn kể cả cuối tuần", "Đồng hồ sinh học cần nhất quán để tạng phủ đồng bộ."),
    ]
    rows = ""
    for i, (bg, fg, title, desc) in enumerate(rules):
        border = "border-bottom:1px solid var(--cream-2);" if i < 6 else ""
        rows += (
            f'<div style="display:grid;grid-template-columns:56px 1fr;{border}">'
            f'<div style="background:{bg};display:flex;align-items:center;justify-content:center;'
            f'font-family:var(--f-serif);font-size:1.3rem;color:{fg};">{i+1}</div>'
            f'<div style="padding:var(--s4);">'
            f'<div style="font-size:.87rem;font-weight:600;color:var(--ink);">{title}</div>'
            f'<p style="font-size:.81rem;color:var(--ink-3);margin-top:4px;">{desc}</p>'
            f'</div></div>'
        )
    return '<div style="display:flex;flex-direction:column;gap:0;border:1px solid var(--cream-2);border-radius:var(--r-lg);overflow:hidden;">' + rows + '</div>'

_art("cn_mat_ngu_pillar","Mất ngủ theo YHCT —","4 thể bệnh và cách điều trị đúng",
    "Cùng mất ngủ nhưng không ai cần điều trị giống nhau. YHCT phân biệt 4 thể bệnh — mỗi thể một phác đồ riêng.",
    f'''<div>{tag_row("Thu Phong · Tâm Đạo","2025","Đọc: 8 phút")}</div>
<div class="prose" style="margin-top:var(--s4);">
<p>YHHĐ nhìn mất ngủ chủ yếu như một triệu chứng và giải quyết bằng thuốc ngủ. YHCT đi sâu hơn một lớp: tìm cơ chế tạng phủ nào mất cân bằng — và cơ chế đó khác nhau ở mỗi người.</p>
<h3>Thể 1: Tâm Thận bất giao</h3>
<p><strong>Biểu hiện:</strong> Khó vào giấc, hay hồi hộp, lo âu, hay quên. <strong>Cơ chế:</strong> Tâm hỏa vượng lên, Thận âm không kéo xuống đủ — Thần không được neo giữ.</p>
<h3>Thể 2: Can khí uất kết</h3>
<p><strong>Biểu hiện:</strong> Tỉnh 1–3h sáng, dễ cáu, ngực tức, liên quan rõ với stress. <strong>Cơ chế:</strong> Can khí tắc do cảm xúc không giải phóng — giờ Can (1–3h) hoạt động mạnh làm tỉnh giấc.</p>
<h3>Thể 3: Khí huyết hư</h3>
<p><strong>Biểu hiện:</strong> Dễ ngủ nhưng không sâu, hay mơ, mặt nhợt, sáng mệt. <strong>Cơ chế:</strong> Huyết hư không nuôi đủ Tâm Thần — Thần lang thang tạo ra mơ.</p>
<h3>Thể 4: Đàm nhiệt nhiễu Tâm</h3>
<p><strong>Biểu hiện:</strong> Bồn chồn, người nóng, miệng đắng, hay ăn nhiều đồ béo. <strong>Cơ chế:</strong> Đàm thấp tích tụ sinh nhiệt, nhiệt bốc lên quấy Tâm Thần.</p>
<div class="callout" style="margin-top:var(--s4);"><p><strong>Xác định đúng thể bệnh là bước không thể bỏ qua.</strong> Biện chứng trực tiếp mới xác định được thể — không thể tự đoán qua triệu chứng đơn lẻ.</p></div>
</div>''')

# 6 Cluster mất ngủ
_art("cn_mat_ngu_c1","Hay tỉnh lúc 1–3h sáng —","Can khí và cách xử lý",
    "Nếu bạn thường xuyên tỉnh vào đúng khung giờ 1–3h sáng — đây là giờ Can kinh trong YHCT.",
    '<div class="prose"><p>Giờ 1h–3h sáng là giờ Can kinh mạnh nhất — Can điều hành lại khí huyết toàn thân. Nếu Can khí bị uất kết, giờ này sẽ bị quấy rầy.</p><h3>Dấu hiệu do Can khí uất</h3><ul><li>Tỉnh rõ, khó ngủ lại ngay</li><li>Hay có suy nghĩ vẩn vơ, vòng quanh</li><li>Buổi sáng: dễ cáu, ngực tức</li></ul><h3>3 thực hành hỗ trợ</h3><ul><li>Thở bụng 5 phút trước khi ngủ</li><li>Không nhìn điện thoại khi tỉnh giữa đêm</li><li>Đi bộ buổi sáng đều đặn — thông Can khí ban ngày</li></ul></div>')

_art("cn_mat_ngu_c2","Ngủ nhiều mơ —","Huyết hư và Tâm không được nuôi",
    "Mơ nhiều không phải chuyện bình thường. Khi Huyết hư, Thần không có chỗ neo — cứ lang thang tạo ra mơ.",
    '<div class="prose"><p>Trong YHCT, giấc ngủ tốt là trạng thái Thần được an tàng vào Tâm — không lang thang. Khi Tâm huyết không đủ nuôi Thần, giấc ngủ sẽ đầy mơ.</p><h3>Biểu hiện Huyết hư gây mơ nhiều</h3><ul><li>Dễ vào giấc nhưng không sâu</li><li>Mơ liên tục, thỉnh thoảng ác mộng</li><li>Sáng dậy mệt dù ngủ đủ giờ</li><li>Mặt nhợt, hay chóng mặt</li></ul><h3>Dưỡng Huyết hỗ trợ</h3><ul><li>Thực phẩm bổ Huyết: mè đen, táo đỏ, long nhãn, gan</li><li>Không bỏ bữa — Tỳ Vị tốt mới sinh Huyết</li><li>Ngủ đúng giờ — Huyết phục hồi ban đêm</li></ul></div>')

_art("cn_mat_ngu_c3","Hồi hộp khó ngủ —","Tâm khí hư hay thần kinh thực vật?",
    "Tim đập nhanh khi nằm xuống, hay hồi hộp buổi tối — phân biệt Tâm khí hư và rối loạn TKTV.",
    '<div class="prose"><div class="callout callout--red" style="margin-bottom:var(--s4);"><p><strong>Cờ đỏ cần khám tim mạch trước:</strong> Hồi hộp kèm khó thở, đau ngực, ngất xỉu hoặc có tiền sử bệnh tim.</p></div><p>Sau khi đã kiểm tra tim mạch bình thường, YHCT nhìn hồi hộp khó ngủ qua thể Tâm khí hư — Thần không được nuôi đủ nên không an.</p><h3>Biểu hiện Tâm khí hư</h3><ul><li>Hồi hộp tăng khi mệt, giảm khi nghỉ đủ</li><li>Hồi hộp về tối hoặc khi nằm xuống</li><li>Kèm mệt mỏi và thở ngắn</li></ul><h3>Dưỡng Tâm</h3><ul><li>Ngủ trước 23h đều đặn</li><li>Thực phẩm dưỡng Tâm: long nhãn, táo đỏ, hạt sen</li><li>Thiền nhẹ 10 phút trước ngủ</li></ul></div>')

_art("cn_mat_ngu_c4","7 nguyên tắc ngủ yên hơn —","theo nhịp tạng phủ YHCT",
    "Không cần thuốc. 7 nguyên tắc từ YHCT cải thiện chất lượng giấc ngủ nếu áp dụng đúng và đều đặn.",
    _build_7_rules())

_art("cn_mat_ngu_c5","Ăn tối muộn có hại giấc ngủ không? —","YHCT giải thích",
    "Câu nói 'bụng no khó ngủ' có cơ sở rõ trong YHCT — không chỉ về tiêu hóa mà về cơ chế Vị khí ảnh hưởng Thần.",
    '<div class="prose"><p>Nguyên tắc YHCT: "<strong>Vị bất hòa tắc ngọa bất an</strong>" — Vị không điều hòa thì giấc ngủ không yên. Khi ăn tối muộn và ăn nhiều, Vị khí bốc lên — nhiệt từ Vị lên Tâm — Thần bị quấy rầy.</p><h3>Ăn tối muộn ảnh hưởng cụ thể</h3><ul><li>Khó vào giấc — cơ thể đang trong chế độ tiêu hóa</li><li>Hay tỉnh trong 2–3 giờ đầu sau khi ngủ</li><li>Mơ nhiều — Vị nhiệt bốc lên nhiễu Thần</li></ul><h3>Nguyên tắc ăn tối</h3><ul><li>Ăn trước 19h — cho Vị 3–4 giờ vận hóa trước ngủ</li><li>Ăn vừa phải, không quá no</li><li>Tránh đồ béo, chiên, cay vào buổi tối</li></ul></div>')

_art("cn_mat_ngu_c6","Ngủ đủ giờ vẫn mệt sáng —","chất lượng quan trọng hơn thời lượng",
    "7–8 tiếng đều đặn mà sáng vẫn mệt — vấn đề không phải thời lượng ngủ mà là chất lượng phục hồi.",
    '<div class="prose"><p>YHHĐ gọi đây là non-restorative sleep. YHCT giải thích qua 3 cơ chế: thiếu nguyên liệu phục hồi (Huyết hư, Âm hư), quá trình phục hồi bị nhiễu (Can khí uất, Vị bất hòa) hoặc ngủ sai nhịp tạng phủ.</p><h3>Kiểm tra nhanh</h3><ul><li>Thường ngủ sau 24h? → Ngủ sai nhịp, mất giờ Can Mật vàng</li><li>Sáng mặt nhợt, hay chóng mặt? → Huyết hư</li><li>Hay tỉnh 1–3h sáng? → Can khí uất</li></ul><h3>Ưu tiên cải thiện</h3><ul><li>Dời giờ ngủ về trước 23h — tác động nhất</li><li>Bổ sung dinh dưỡng dưỡng Huyết</li><li>Nếu 2–3 tuần không cải thiện — cần biện chứng</li></ul></div>')

# ── 5 topic hubs còn lại ─────────────────────────────
def _topic_hub(key, h1, em, sub, body):
    def c(from_file):
        return f'''{cn_hero(h1, em, sub)}
{art_wrap(body, from_file)}'''
    register(key)(c)

_topic_hub("cn_tieu_hoa","Tiêu hóa & Tỳ Vị —","hub cẩm nang Tâm Đạo","Tỳ Vị trong YHCT và 7 nguyên tắc ăn khi Tỳ Vị yếu.",
    '<div class="prose"><p>Tỳ Vị là hệ thống biến hóa thức ăn thành khí huyết nuôi toàn thân. Khi Tỳ Vị yếu — không chỉ tiêu hóa bị ảnh hưởng mà cả năng lượng, giấc ngủ và cảm xúc.</p><h3>Biểu hiện Tỳ Vị yếu</h3><ul><li>Ăn ít vẫn đầy bụng, khó tiêu sau ăn</li><li>Ợ hơi, buồn nôn sau ăn</li><li>Phân lỏng hoặc không đều</li><li>Người mệt sau ăn</li></ul><h3>7 nguyên tắc ăn khi Tỳ Vị yếu</h3><ul><li>Ăn ấm — Tỳ ưa ấm, ghét lạnh</li><li>Ăn đúng giờ — 7–9h là giờ Vị mạnh</li><li>Ăn vừa no — không quá no</li><li>Không ăn khi căng thẳng — Can khắc Tỳ</li><li>Ưu tiên thực phẩm dễ tiêu: cháo, súp</li><li>Hạn chế đồ ngọt quá (hại Tỳ)</li><li>Đi bộ nhẹ sau ăn 10–15 phút</li></ul></div>')

_topic_hub("cn_met_moi","Mệt mỏi & Khí huyết —","cẩm nang YHCT Tâm Đạo","3 dạng mệt mỏi theo YHCT và cách phục hồi năng lượng từ nền.",
    '<div class="prose"><p>YHCT giải thích mệt mỏi qua 3 cơ chế: Khí hư (mệt sau gắng sức nhỏ), Huyết hư (mặt nhợt, hay quên) và Dương hư (lạnh tay chân, sợ gió). Mỗi thể cần bổ dưỡng theo hướng riêng.</p><h3>Phục hồi khí huyết từ nền</h3><ul><li>Ngủ trước 23h — ban đêm là lúc Huyết phục hồi</li><li>Ăn đủ bữa, không bỏ sáng</li><li>Thực phẩm bổ khí: gạo, đậu, thịt gà</li><li>Thực phẩm bổ huyết: mè đen, táo đỏ, long nhãn</li><li>Vận động nhẹ đều đặn</li></ul></div>')

_topic_hub("cn_cang_thang","Căng thẳng & lo âu —","Can khí uất kết","Can khí uất kết và 3 thực hành điều hòa cảm xúc.",
    '<div class="prose"><p>Trong YHCT, Can là tạng điều tiết cảm xúc. Khi stress tích lũy mà không được giải tỏa, Can khí bị uất kết — ảnh hưởng toàn thân.</p><h3>Biểu hiện Can khí uất kết</h3><ul><li>Hay thở dài, ngực tức</li><li>Dễ cáu, tâm trạng thất thường</li><li>Lo âu, khó kiểm soát suy nghĩ vòng quanh</li><li>Tỉnh 1–3h sáng</li></ul><h3>3 thực hành điều hòa</h3><ul><li>Thở bụng sâu 5 phút mỗi ngày</li><li>Đi bộ buổi sáng đều đặn — thông Can khí</li><li>Không kìm nén: viết nhật ký cảm xúc</li></ul></div>')

_topic_hub("cn_dau_nhuc","Đau nhức cơ xương khớp —","cẩm nang YHCT","Khí huyết ngưng trệ và dưỡng sinh hỗ trợ đau nhức mạn tính.",
    '<div class="prose"><p>Nguyên tắc YHCT: "thông thì không đau, tắc thì đau". Khi khí huyết không lưu thông qua một vùng — nơi đó sẽ đau.</p><h3>Dưỡng sinh hỗ trợ</h3><ul><li>Giữ ấm vùng đau — tránh gió lạnh trực tiếp</li><li>Không ngồi yên quá 1 giờ</li><li>Stretching buổi sáng nhẹ</li><li>Thực phẩm chống viêm: gừng, nghệ, cá béo</li></ul></div>')

_topic_hub("cn_phu_nu","Phụ nữ trung niên & nội tiết —","cẩm nang YHCT","Thận âm hư và dưỡng sinh giai đoạn chuyển tiếp.",
    '<div class="prose"><p>Trong YHCT, giai đoạn tiền mãn kinh tương ứng với Thận âm hư — nền âm suy giảm sinh ra hư nhiệt: bốc hỏa, đổ mồ hôi đêm, mất ngủ.</p><h3>Dưỡng sinh giai đoạn chuyển tiếp</h3><ul><li>Thực phẩm dưỡng Thận âm: mè đen, đậu đen, cá</li><li>Ngủ đủ, ngủ đúng giờ</li><li>Tập nhẹ: yoga, đi bộ</li><li>Hạn chế rượu bia, thức ăn cay nóng</li></ul></div>')

# ── Hiểu cơ thể hub + 6 expert explainers ──────────────
@register("cn_hieu_co_the")
def c(from_file):
    experts = [("cn_ty_vi_yeu","Tỳ Vị yếu","Trung tâm tiêu hóa và hấp thu"),
               ("cn_can_khi_uat","Can khí uất kết","Cảm xúc đi sâu vào cơ thể"),
               ("cn_tam_khi_hu","Tâm khí hư","Tinh thần cần được nuôi dưỡng"),
               ("cn_than_am_hu","Thận âm hư","Nền năng lượng sâu bị suy"),
               ("cn_khi_huyet_kem","Khí huyết kém","Nguồn sống của cơ thể"),
               ("cn_bien_chung","Biện chứng luận trị","Nền tảng YHCT cá nhân hóa"),]
    cards = "".join(f'<a href="{rel_path(from_file,k)}" class="card" style="text-decoration:none;color:inherit;padding:var(--s3) var(--s4);"><div class="card-title" style="font-size:.92rem;">{t}</div><p class="card-desc" style="font-size:.76rem;">{d}</p></a>' for k,t,d in experts)
    return f'''{cn_hero("Hiểu cơ thể theo YHCT —","tạng phủ, khí huyết và cân bằng","Những khái niệm YHCT giải thích đơn giản để hiểu được — và đủ sâu để áp dụng vào cuộc sống.")}
<section class="section section--white"><div class="wrap">
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s7);">
    <div>
      <h2 class="section-title sr d1" style="margin-bottom:var(--s5);">5 tạng chính</h2>
      <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:10px;" class="sr d1">
        {"".join(f'<div style="text-align:center;padding:12px;background:var(--pale);border-radius:var(--r-sm);"><div style="font-size:1.3rem;margin-bottom:4px;">{icon}</div><div style="font-size:.77rem;font-weight:600;color:var(--ink);">{t}</div><div style="font-size:.68rem;color:var(--ink-4);">{d}</div></div>' for icon,t,d in [("❤️","Tâm","Tinh thần · Tư duy"),("🫁","Phế","Hô hấp · Da · Miễn dịch"),("🟤","Tỳ","Tiêu hóa · Năng lượng"),("🟢","Can","Cảm xúc · Dòng khí"),("🔵","Thận","Nền năng lượng")])}
      </div>
    </div>
    <div>
      <h2 class="section-title sr d1" style="margin-bottom:var(--s5);">6 bài chuyên sâu</h2>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;" class="sr d1">{cards}</div>
    </div>
  </div>
</div></section>'''

def _expert(key, h1, em, sub, body):
    def c(from_file):
        return f'''{cn_hero(h1, em, sub)}
<section class="section section--white"><div class="wrap-md">
  {body}
  <div style="margin-top:var(--s5);">{build_author_box(from_file)}</div>
  <div style="margin-top:var(--s4);"><div class="related-block"><div class="related-title">Đọc tiếp</div><div class="related-links"><a href="{rel_path(from_file,"cn_hieu_co_the")}">→ Hub Hiểu cơ thể</a><a href="{rel_path(from_file,"ht_quiz")}">→ Quiz tự soi thể trạng</a></div></div></div>
</div></section>'''
    register(key)(c)

_expert("cn_ty_vi_yeu","Tỳ Vị yếu —","cơ chế và cách nhận biết","Tỳ Vị không chỉ là dạ dày — đây là hệ thống biến hóa thức ăn thành khí huyết nuôi toàn thân.",
    '<div class="prose"><p>Tỳ (Spleen) và Vị (Stomach) là cặp tạng phủ trung tâm của hệ tiêu hóa và hấp thu. Tỳ chuyển hóa thức ăn thành Tông khí và Tinh huyết. Tỳ Vị yếu ảnh hưởng không chỉ tiêu hóa — mà toàn bộ cơ thể.</p><h3>Biểu hiện</h3><ul><li>Ăn ít vẫn đầy, khó tiêu sau ăn</li><li>Buồn nôn, ợ hơi thường xuyên</li><li>Phân lỏng hoặc không thành khuôn</li><li>Người mệt, chân tay nặng nề</li></ul><h3>Nguyên nhân thường gặp</h3><ul><li>Ăn uống lạnh, sống nhiều</li><li>Bỏ bữa hoặc ăn không đúng giờ</li><li>Căng thẳng — Can khắc Tỳ</li><li>Thuốc kháng sinh dài ngày</li></ul><h3>Dưỡng sinh hỗ trợ Tỳ Vị</h3><ul><li>Ăn ấm: Tỳ ưa nhiệt</li><li>Ăn đúng giờ: 7–9h là giờ Vị mạnh</li><li>Ăn vừa no: Tỳ cần không gian vận hóa</li><li>Đi bộ nhẹ sau ăn giúp Tỳ khí lưu thông</li></ul></div>')

_expert("cn_can_khi_uat","Can khí uất kết —","khi cảm xúc đi sâu vào cơ thể","Can là tạng điều tiết cảm xúc và dòng chảy khí huyết. Khi stress kéo dài mà không giải tỏa — Can khí bị uất.",
    '<div class="prose"><p>Can (Liver) phụ trách sơ tiết — điều tiết dòng chảy khí huyết toàn thân và điều hòa cảm xúc. Khi cảm xúc bị kìm nén kéo dài, Can khí uất kết và ảnh hưởng toàn thân.</p><h3>Biểu hiện</h3><ul><li>Hay thở dài, ngực tức, khó chịu sườn</li><li>Dễ cáu gắt, tâm trạng thất thường</li><li>Lo âu, suy nghĩ vòng quanh</li><li>Tỉnh 1–3h sáng (giờ Can)</li><li>Tiêu hóa kém khi căng thẳng</li></ul><h3>Nguyên tắc Can ưa thông — ghét tắc</h3><ul><li>Thở bụng sâu — giải phóng Can khí</li><li>Đi bộ buổi sáng — vận động nhẹ thông khí tự nhiên</li><li>Không kìm nén: viết nhật ký cảm xúc</li></ul></div>')

_expert("cn_tam_khi_hu","Tâm khí hư —","khi tinh thần cần được nuôi dưỡng","Tâm là nơi ở của Thần (tinh thần, ý thức). Khi Tâm khí hư, Thần không được neo giữ đúng chỗ.",
    '<div class="prose"><p>Trong YHCT, Tâm là tạng điều khiển hoạt động tinh thần. Khi Tâm khí hư, Thần không được nuôi dưỡng và neo giữ, dẫn đến hồi hộp, lo âu và mất ngủ.</p><h3>Biểu hiện</h3><ul><li>Hay hồi hộp, tim đập loạn</li><li>Lo âu không rõ lý do</li><li>Khó vào giấc — nằm xuống lại nghĩ nhiều</li><li>Hay quên, khó tập trung</li></ul><h3>Dưỡng Tâm</h3><ul><li>Ngủ trước 23h đều đặn</li><li>Thiền hoặc thở chánh niệm 10 phút trước ngủ</li><li>Thực phẩm dưỡng Tâm: long nhãn, táo đỏ, hạt sen</li><li>Giảm caffeine sau 14h</li></ul></div>')

_expert("cn_than_am_hu","Thận âm hư —","nền năng lượng sâu bị suy giảm","Thận nắm giữ 'tinh' — nền năng lượng gốc. Khi Thận âm hư, phần mát thiếu, sinh ra hư nhiệt.",
    '<div class="prose"><p>Thận có hai cực: Thận âm (mát, nuôi dưỡng) và Thận dương (ấm, vận động). Khi Thận âm hư — phần âm không đủ kiềm chế dương, sinh ra hư nhiệt.</p><h3>Biểu hiện</h3><ul><li>Bốc hỏa từng cơn</li><li>Đổ mồ hôi về đêm</li><li>Lưng đau nhức âm ỉ</li><li>Miệng khô, họng khô buổi tối</li><li>Hay quên, tập trung kém</li></ul><h3>Dưỡng Thận âm</h3><ul><li>Ngủ đủ giấc, ngủ trước 23h</li><li>Thực phẩm dưỡng Thận âm: mè đen, đậu đen, cá</li><li>Tránh rượu bia, thức ăn cay nóng</li><li>Tập nhẹ nhàng — không ra nhiều mồ hôi</li></ul></div>')

_expert("cn_khi_huyet_kem","Khí huyết kém —","khi nguồn sống của cơ thể không đủ","Khí là năng lượng vận hành. Huyết là dinh dưỡng nuôi tế bào. Khi một bên thiếu — bệnh sinh ra.",
    '<div class="prose"><p>Khí (Qi) vận hành mọi chức năng sinh lý. Huyết nuôi tế bào và neo giữ thần kinh. Khí sinh Huyết, Huyết dưỡng Khí — hai bên tương sinh và tương ảnh hưởng.</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s3);margin:var(--s3) 0;"><div style="background:var(--pale);padding:var(--s3);border-radius:var(--r-sm);"><strong style="font-size:.8rem;">Khí hư nổi bật</strong><ul style="margin-top:6px;font-size:.82rem;"><li>Mệt sau gắng sức nhỏ</li><li>Thở ngắn, thở dài</li><li>Mồ hôi tự ra</li></ul></div><div style="background:var(--pale);padding:var(--s3);border-radius:var(--r-sm);"><strong style="font-size:.8rem;">Huyết hư nổi bật</strong><ul style="margin-top:6px;font-size:.82rem;"><li>Mặt nhợt, môi nhợt</li><li>Chóng mặt, hay quên</li><li>Tay chân tê</li></ul></div></div><h3>Phục hồi</h3><ul><li>Ăn đủ bữa, không bỏ sáng</li><li>Bổ khí: gạo, đậu, thịt gà</li><li>Bổ huyết: mè đen, táo đỏ, long nhãn, gan</li><li>Ngủ đủ — ban đêm là lúc Huyết phục hồi</li></ul></div>')

_expert("cn_bien_chung","Biện chứng luận trị —","nền tảng của YHCT cá nhân hóa","Tại sao cùng bệnh nhưng không ai được chữa giống nhau? Đây là nguyên tắc cốt lõi của YHCT.",
    '<div class="prose"><p><strong>Biện chứng</strong> là xác định chính xác thể bệnh qua tứ chẩn (vọng–văn–vấn–thiết). <strong>Luận trị</strong> là từ thể bệnh ra phác đồ. Hai bước này không thể tách rời.</p><div class="callout" style="margin-bottom:var(--s4);"><p><strong>Ví dụ:</strong> Hai người đều mất ngủ. Người A khó vào giấc, hay hồi hộp → Tâm Thận bất giao. Người B tỉnh 1–3h, hay cáu → Can khí uất kết. Phác đồ hoàn toàn khác nhau.</p></div><h3>Tứ chẩn</h3><ul><li>Vọng: Quan sát — sắc mặt, lưỡi, thần khí</li><li>Văn: Nghe, ngửi — giọng nói, hơi thở</li><li>Vấn: Hỏi — triệu chứng, lối sống, cảm xúc</li><li>Thiết: Bắt mạch — nhịp, lực, hình mạch</li></ul><p>Đây là lý do buổi khám tại Tâm Đạo cần 45–60 phút — đủ để làm đúng tứ chẩn.</p></div>')

# ── Dưỡng sinh hub + 4 sub-pages ────────────────────
@register("cn_duong_sinh")
def c(from_file):
    trus = [("cn_an_uong","🍵","Ăn uống đúng thể trạng","Ăn gì, khi nào, thực phẩm theo thể bệnh.","Xem ăn uống"),
            ("cn_sinh_hoat","🌙","Sinh hoạt đúng nhịp","12 giờ tạng phủ và nhịp ngày phù hợp.","Xem sinh hoạt"),
            ("cn_van_dong","🚶","Vận động phù hợp","Không phải ai cũng cần tập nặng.","Xem vận động"),
            ("cn_cam_xuc","🧘","Cảm xúc & sức khỏe","7 cảm xúc ảnh hưởng tạng phủ.","Xem cảm xúc"),]
    cards = "".join(hub_card(rel_path(from_file,k),icon,t,d,lt) for k,icon,t,d,lt in trus)
    return f'''{cn_hero("Dưỡng sinh 4 trụ cột —","cá nhân hóa theo thể trạng","Không ai cần ăn giống nhau. Không ai cần ngủ giờ giống nhau. Dưỡng sinh đúng là dưỡng sinh phù hợp với thể trạng riêng của bạn.")}
<section class="section section--white"><div class="wrap"><div class="hub-grid hub-grid--4 sr d1">{cards}</div></div></section>'''

_topic_hub("cn_an_uong","Ăn uống theo thể trạng —","nguyên tắc YHCT","Không phải kiêng khem — là ăn đúng thể trạng, đúng mùa và đúng giờ.",
    '<div class="prose"><h3>Nguyên tắc cơ bản</h3><ul><li>Ăn ấm — Tỳ ưa ấm, ghét lạnh</li><li>Ăn đúng giờ — 7–9h là giờ Vị mạnh nhất</li><li>Ăn vừa no — không quá no hại Tỳ</li><li>Không ăn khi căng thẳng — Can khắc Tỳ</li></ul><h3>Thực phẩm theo thể trạng</h3><ul><li>Khí hư: gạo lứt, thịt gà, đậu hủ, táo đỏ</li><li>Huyết hư: mè đen, gan, long nhãn, táo đỏ</li><li>Âm hư (nhiệt): lê, rau xanh, đậu xanh, dưa leo</li><li>Dương hư (lạnh): gừng, hành, tỏi, hạt sen</li></ul></div>')

_topic_hub("cn_sinh_hoat","Sinh hoạt đúng nhịp —","tạng phủ và nhịp sinh học","YHCT cho rằng mỗi tạng có giờ mạnh và giờ nghỉ. Sinh hoạt ngược nhịp là nguyên nhân gây bệnh.",
    '<div class="prose"><h3>12 giờ tạng phủ quan trọng nhất</h3><ul><li>23h–1h: Giờ Mật — ngủ sâu, không thức khuya</li><li>1h–3h: Giờ Can — Can huyết phục hồi; tỉnh giờ này: Can có vấn đề</li><li>3h–5h: Giờ Phế — không tập nặng sáng sớm</li><li>7h–9h: Giờ Vị — ăn sáng tốt nhất</li><li>11h–13h: Giờ Tâm — nghỉ trưa nhẹ</li></ul><h3>Nguyên tắc sinh hoạt</h3><ul><li>Ngủ trước 23h — quan trọng nhất</li><li>Thức dậy đúng giờ — không ngủ nướng quá</li><li>Nghỉ trưa 20–30 phút nếu có thể</li></ul></div>')

_topic_hub("cn_van_dong","Vận động theo thể trạng —","không phải theo trend","Người Khí hư không nên tập cardio cường độ cao. Vận động đúng thể trạng — nhẹ nhưng đều.",
    '<div class="prose"><h3>Nguyên tắc vận động YHCT</h3><ul><li>Vận động phải thông khí — không làm kiệt sức hoàn toàn</li><li>Mồ hôi vừa phải là tốt — không vã mồ hôi nhiều mỗi ngày</li></ul><h3>Theo thể trạng</h3><ul><li>Khí hư: Đi bộ chậm, thái cực quyền — TRÁNH HIIT</li><li>Huyết hư: Yoga nhẹ, đi bộ, bơi lội nhẹ</li><li>Dương hư: Tập buổi sáng — tránh bơi nước lạnh</li><li>Âm hư: Yoga, thiền — tránh ra quá nhiều mồ hôi</li></ul></div>')

_topic_hub("cn_cam_xuc","Cảm xúc và sức khỏe —","Can khí và hệ thần kinh","7 loại cảm xúc đều có tác động cụ thể đến tạng phủ. Quản lý cảm xúc là y học — không phải xa xỉ.",
    '<div class="prose"><h3>7 cảm xúc và tạng phủ</h3><ul><li>Giận dữ: Hại Can — tăng huyết áp, đau đầu</li><li>Vui mừng quá mức: Hại Tâm — rối loạn nhịp tim</li><li>Lo lắng: Hại Tỳ — tiêu hóa kém, chán ăn</li><li>Buồn bã: Hại Phế — khó thở, miễn dịch yếu</li><li>Sợ hãi: Hại Thận — mất ngủ, lưng đau</li></ul><h3>Thực hành điều hòa</h3><ul><li>Thở bụng sâu — kích hoạt TKTV phó giao cảm</li><li>Đi bộ thiên nhiên — thông Can khí</li><li>Viết nhật ký cảm xúc — giải phóng năng lượng bị nén</li></ul></div>')

# ── Theo mùa ─────────────────────────────────────────
@register("cn_theo_mua")
def c(from_file):
    muas = [("cn_mua_xuan","🌸","Mùa Xuân","Dưỡng Can, ra ngoài, ăn xanh nhẹ"),
            ("cn_mua_ha","☀️","Mùa Hạ","Dưỡng Tâm, thanh nhiệt, ngủ muộn thức sớm"),
            ("cn_mua_thu","🍂","Mùa Thu","Dưỡng Phế, ăn dưỡng ẩm, ngủ sớm hơn"),
            ("cn_mua_dong","❄️","Mùa Đông","Dưỡng Thận, ngủ sớm, ăn ấm, bổ khí"),]
    cards = "".join(hub_card(rel_path(from_file,k),icon,t,d) for k,icon,t,d in muas)
    return f'''{cn_hero("Dưỡng sinh theo mùa —","Xuân Hạ Thu Đông","Sống thuận theo nhịp thiên nhiên giúp cơ thể không phải bù đắp — cách dưỡng sinh tiết kiệm năng lượng nhất.")}
<section class="section section--white"><div class="wrap"><div class="hub-grid hub-grid--4 sr d1">{cards}</div></div></section>'''

for _key, _icon, _h1, _em, _sub, _tang, _nen, _tranh in [
    ("cn_mua_xuan","🌸","Dưỡng sinh mùa Xuân —","Dưỡng Can và khởi đầu","Xuân là mùa của Can. Khí dương bắt đầu thăng lên, cơ thể mở rộng và khởi động.","Dưỡng Can","Ra ngoài nhiều hơn · Ăn xanh nhẹ · Tập buổi sáng","Tránh chua quá · Tránh rượu nhiều · Không ngồi nhiều"),
    ("cn_mua_ha","☀️","Dưỡng sinh mùa Hạ —","Dưỡng Tâm và thanh nhiệt","Hạ là mùa của Tâm. Khí dương cực thịnh — cơ thể cần giữ thăng bằng để không sinh Tâm hỏa.","Dưỡng Tâm","Thanh nhiệt · Ngủ muộn hơn thức sớm hơn · Ăn mát","Tránh đồ lạnh quá · Tránh nắng gắt · Tránh tức giận"),
    ("cn_mua_thu","🍂","Dưỡng sinh mùa Thu —","Dưỡng Phế và thu vào","Thu là mùa của Phế. Khí dương thu vào, cơ thể bắt đầu gom lại — cần dưỡng ẩm và bảo vệ hô hấp.","Dưỡng Phế","Ăn dưỡng ẩm · Ngủ sớm hơn · Tránh gió hanh","Tránh khô hanh · Tránh buồn bã kéo dài"),
    ("cn_mua_dong","❄️","Dưỡng sinh mùa Đông —","Dưỡng Thận và tàng trữ","Đông là mùa của Thận — mùa tàng trữ năng lượng cho cả năm. Ngủ nhiều hơn, ăn ấm hơn, vận động nhẹ hơn.","Dưỡng Thận","Ngủ sớm ngủ nhiều · Ăn ấm · Giữ ấm người","Tránh lạnh · Tránh thức khuya · Không ra gió quá nhiều"),
]:
    def _make(icon, tang, nen, tranh):
        def _c(from_file):
            return f'''{cn_hero(_h1, _em, _sub)}
<section class="section section--white"><div class="wrap-md">
  <div style="display:grid;grid-template-columns:180px 1fr;gap:var(--s7);align-items:start;" class="sr d1">
    <div style="text-align:center;padding:var(--s5);background:var(--cream);border-radius:var(--r-xl);">
      <div style="font-size:4rem;margin-bottom:var(--s2);">{icon}</div>
      <div style="font-family:var(--f-serif);font-size:1rem;color:var(--ink);">{tang}</div>
    </div>
    <div class="prose">
      <h3>Nên làm trong mùa này</h3><p>{nen}</p>
      <h3>Cần tránh</h3><p>{tranh}</p>
      <h3>Thực phẩm phù hợp</h3><p>Ưu tiên thực phẩm phù hợp tạng khí mùa này. Ăn đủ ấm, đúng giờ, không bỏ bữa sáng. Uống nước ấm thay nước lạnh.</p>
    </div>
  </div>
  <div style="margin-top:var(--s5);">{build_author_box(from_file)}</div>
</div></section>'''
        return _c
    register(_key)(_make(_icon, _tang, _nen, _tranh))

# ── Theo nhóm người ──────────────────────────────────
@register("cn_theo_nhom")
def c(from_file):
    nhoms = [("cn_phu_nu_3550","💗","Phụ nữ 35–50 tuổi","Giai đoạn chuyển tiếp nội tiết và dưỡng sinh đặc thù"),
             ("cn_nam_cong_so","💼","Nam giới công sở","Mệt mỏi, stress, ngủ kém — nhóm vấn đề phổ biến nhất"),
             ("cn_nguoi_nha","👨‍👩‍👧","Người nhà hỏi thay","Cách mô tả đúng và chuẩn bị khi đưa người thân đến khám"),]
    cards = "".join(hub_card(rel_path(from_file,k),icon,t,d) for k,icon,t,d in nhoms)
    return f'''{cn_hero("Cẩm nang theo nhóm người —","đọc đúng cho từng hoàn cảnh","Mỗi nhóm người có hoàn cảnh sức khỏe và lối sống khác nhau — cẩm nang phù hợp hữu ích hơn cẩm nang chung chung.")}
<section class="section section--white"><div class="wrap"><div class="hub-grid sr d1">{cards}</div></div></section>'''

_topic_hub("cn_phu_nu_3550","Phụ nữ 35–50 tuổi —","giai đoạn chuyển tiếp cần hiểu đúng","Thận âm hư, bốc hỏa, kiệt sức — hiểu đúng để chăm đúng.",
    '<div class="prose"><h3>Thận âm hư — cơ chế YHCT</h3><p>Giai đoạn tiền mãn kinh tương ứng với Thận âm hư — nền âm suy giảm, không còn đủ làm mát và cân bằng. Sinh ra bốc hỏa, đổ mồ hôi đêm, mất ngủ.</p><h3>Biểu hiện thường gặp</h3><ul><li>Bốc hỏa từng cơn</li><li>Đổ mồ hôi đêm</li><li>Mất ngủ, hay tỉnh đêm</li><li>Kiệt sức không rõ nguyên nhân</li><li>Tâm trạng thay đổi thất thường</li></ul><h3>Dưỡng sinh</h3><ul><li>Thực phẩm dưỡng âm: mè đen, đậu đen, cá, trứng</li><li>Ngủ đủ, ngủ đúng giờ</li><li>Tập nhẹ: yoga, đi bộ</li><li>Hạn chế rượu bia, thức ăn cay nóng</li></ul></div>')

_topic_hub("cn_nam_cong_so","Nam giới công sở —","mệt mỏi, stress và dưỡng sinh","Stress, ngủ kém, tiêu hóa kém, bia rượu — nhóm vấn đề phổ biến nhất ở nam giới công sở 30–50 tuổi.",
    '<div class="prose"><h3>Nhóm vấn đề phổ biến nhất</h3><ul><li>Can khí uất kết: stress tích lũy, ngực tức, dễ cáu</li><li>Tỳ Vị hư: bia rượu + ăn uống thất thường</li><li>Khí huyết hư: làm việc nhiều, ngủ ít</li><li>Thận dương hư sau 40: lưng yếu, lạnh, mất lực</li></ul><h3>Nguyên tắc dưỡng sinh cho nam công sở</h3><ul><li>Ngủ trước 23h — không thay bằng ngủ bù</li><li>Hạn chế bia rượu — hại Tỳ và Thận</li><li>Ăn sáng đều đặn</li><li>Đi bộ 20–30 phút — không cần gym mỗi ngày</li></ul></div>')

_topic_hub("cn_nguoi_nha","Người nhà hỏi thay —","cách chuẩn bị và mô tả đúng","Đang dành thời gian tìm hiểu cho người mình thương — điều đó không phải ai cũng làm.",
    '<div class="prose"><h3>Thông tin cần có để mô tả đúng</h3><ul><li>Triệu chứng chính: bắt đầu từ khi nào, tần suất</li><li>Lịch sử điều trị: đã dùng thuốc gì, đã khám đâu</li><li>Lối sống: giờ ngủ, ăn uống, áp lực công việc</li></ul><h3>Khi đi cùng người thân đến khám</h3><ul><li>Mang theo đơn thuốc hoặc xét nghiệm hiện tại</li><li>Ghi lại câu hỏi muốn hỏi bác sĩ trước khi đến</li><li>Có thể ở lại trong buổi khám nếu người thân muốn</li></ul><h3>Khi nào nên đưa người thân đến khám trực tiếp</h3><p>Nếu triệu chứng kéo dài hơn 4 tuần, ảnh hưởng nhiều đến sinh hoạt, hoặc có sụt cân, sốt kéo dài — nên đến cơ sở y tế để được đánh giá trực tiếp.</p></div>')

# ── Bridge + Tải về + Wellness + Sai lầm ─────────────
@register("cn_bat_dau")
def c(from_file):
    options = [("ht_quiz","🎯","Tôi chưa rõ vấn đề","Làm quiz tự soi 12 câu — gợi ý bài đọc phù hợp"),
               ("tn_cam_nang","📗","Tôi muốn tự chăm trước","Cẩm nang PDF miễn phí — tải về dùng ngay"),
               ("lh_hub","💬","Tôi muốn được định hướng","Nhắn Zalo — không áp lực, không vội"),]
    cards = "".join(f'<a href="{rel_path(from_file,k)}" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.5rem;margin-bottom:12px;">{icon}</div><div class="card-title">{t}</div><p class="card-desc">{d}</p></a>' for k,icon,t,d in options)
    return f'''{cn_hero("Đọc xong nhưng vẫn —","chưa biết bắt đầu từ đâu?","Cẩm nang cho bạn kiến thức — trang này giúp bạn tìm bước hành động phù hợp.")}
<section class="section section--cream"><div class="wrap"><div class="hub-grid sr d1">{cards}</div></div></section>'''

@register("cn_tai_ve")
def c(from_file):
    pdfs = [("🌙","Tải về","7 nguyên tắc ngủ yên hơn","Can khí, nhịp sinh học và 3 thực hành buổi tối.","PDF · 8–10 trang"),
            ("🍵","Tải về","Ăn khi Tỳ Vị yếu","7 nguyên tắc ăn uống và thực phẩm cần thiết.","PDF · 8–10 trang"),
            ("⚡","Tải về","Dưỡng sinh 1 tuần cho người hay mệt","Lịch 7 ngày: ngủ, ăn, vận động nhẹ, checklist.","PDF · 12 trang"),
            ("🌊","Tải về","3 thực hành điều hòa Can khí","Thở, đi bộ, viết nhật ký — cho người hay stress.","PDF · 6–8 trang"),
            ("💗","Tải về","Cẩm nang phụ nữ sau 40","Thận âm hư, giai đoạn chuyển tiếp và dưỡng sinh.","PDF · 10–12 trang"),
            ("🌱","Tải về","7 ngày khởi đầu dưỡng sinh","Không cần biết gì trước. Checklist sáng/tối đơn giản.","PDF · 10 trang"),]
    items = "".join(f'<div style="display:flex;gap:var(--s4);padding:var(--s4);background:var(--white);border:1px solid var(--cream-2);border-radius:var(--r-md);" class="sr d1"><div style="width:72px;height:96px;border-radius:var(--r-sm);background:var(--cream-2);display:flex;align-items:center;justify-content:center;font-size:2rem;flex-shrink:0;">{icon}</div><div><div style="font-family:var(--f-serif);font-size:1rem;color:var(--ink);margin-bottom:5px;">{title}</div><p style="font-size:.79rem;color:var(--ink-4);margin-bottom:10px;">{desc}</p><div style="font-size:.7rem;color:var(--ink-4);margin-bottom:10px;">Tác giả: Thu Phong – Tâm Đạo Y Quán · {size}</div><a href="{BRAND["zalo"]}" class="btn btn-secondary" style="font-size:.78rem;" target="_blank">Tải miễn phí →</a></div></div>' for icon,_,title,desc,size in pdfs)
    return f'''{cn_hero("Cẩm nang tải về miễn phí —","không cần đăng ký email","6 cẩm nang PDF theo 6 vấn đề phổ biến nhất — tải về ngay, dùng ngay.")}
<section class="section section--cream"><div class="wrap"><div style="display:flex;flex-direction:column;gap:var(--s3);">{items}</div></div></section>'''

@register("cn_wellness")
def c(from_file):
    return f'''{cn_hero("Wellness Circle —","cộng đồng dưỡng sinh Tâm Đạo","Không phải group bán hàng. Là nơi học và thực hành dưỡng sinh cùng nhau.")}
<section class="section section--white"><div class="wrap-md">
  <div class="callout callout--sage sr" style="margin-bottom:var(--s5);"><p><strong>Wellness Circle không phải nhóm mua bán.</strong> Không áp lực mua gói. Không phí tham gia.</p></div>
  <div class="hub-grid sr d1">
    <div class="card"><div style="font-size:1.5rem;margin-bottom:var(--s2);">📚</div><div class="card-title">Kiến thức dưỡng sinh</div><p class="card-desc">Chia sẻ kiến thức YHCT và dưỡng sinh theo chu kỳ từ Thu Phong.</p></div>
    <div class="card"><div style="font-size:1.5rem;margin-bottom:var(--s2);">🎙️</div><div class="card-title">Workshop miễn phí</div><p class="card-desc">Các buổi chia sẻ nhóm nhỏ và livestream theo chủ đề hàng tháng.</p></div>
    <div class="card"><div style="font-size:1.5rem;margin-bottom:var(--s2);">🤝</div><div class="card-title">Cộng đồng thật</div><p class="card-desc">Nhóm nhỏ — tương tác thật. Hỏi đáp trực tiếp.</p></div>
  </div>
  <div style="text-align:center;margin-top:var(--s5);"><a href="{BRAND["zalo"]}" class="btn btn-secondary" target="_blank">Nhắn Zalo để tham gia →</a></div>
</div></section>'''

@register("cn_sai_lam")
def c(from_file):
    items = [("Bổ không đúng thể","Nhân sâm, đông trùng, linh chi uống vì 'nghe nói tốt' mà không biết mình thuộc thể nào. Người âm hư nhiệt uống nhân sâm (bổ dương) sẽ bốc hỏa nặng hơn. Bổ sai thể còn tệ hơn không bổ."),
             ("Dừng thuốc sớm vì thấy đỡ rồi","Triệu chứng có thể giảm sau 1–2 tuần nhưng gốc bệnh chưa điều chỉnh. Dừng giữa chừng thường khiến bệnh tái phát — và lần sau điều trị khó hơn."),
             ("Ăn kiêng cực đoan khi điều trị","YHCT không có danh sách thực phẩm cấm tuyệt đối cho tất cả. Kiêng quá mức làm Tỳ Vị yếu, không hấp thu được thuốc, cơ thể thiếu nguyên liệu phục hồi."),
             ("Tự mua thuốc theo công thức mạng","Bài thuốc cổ điển được viết cho thể bệnh cụ thể — không phải cho tất cả mọi người bị cùng tên bệnh. Tự pha mà không biện chứng có thể gây hại."),
             ("Bỏ qua dưỡng sinh vì nghĩ thuốc là đủ","Thuốc YHCT không thể làm việc độc lập với lối sống. Ngủ 2h sáng + ăn uống thất thường + stress không giải tỏa — thuốc tốt đến đâu cũng giới hạn."),]
    rows = "".join(f'<div style="padding:var(--s5);border-bottom:1px solid var(--cream-2);"><div class="eyebrow eyebrow--red" style="margin-bottom:8px;">Sai lầm {i+1}</div><h3 style="font-family:var(--f-serif);font-size:1.05rem;font-weight:400;color:var(--ink);margin-bottom:8px;">{t}</h3><p style="font-size:.85rem;color:var(--ink-3);">{d}</p></div>' for i,(t,d) in enumerate(items))
    return f'''{cn_hero("Sai lầm thường gặp —","khi tự chăm sóc theo YHCT","5 sai lầm phổ biến mà nhiều người không nhận ra — cho đến khi kết quả không như mong đợi.")}
<section class="section section--white"><div class="wrap-md">
  <div style="border:1px solid var(--cream-2);border-radius:var(--r-xl);overflow:hidden;" class="sr d1">{rows}</div>
  <div style="margin-top:var(--s4);">{build_author_box(from_file)}</div>
</div></section>'''
