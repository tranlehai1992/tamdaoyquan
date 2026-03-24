"""content_ho_tro.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_site import register, rel_path, build_hero, build_related, build_author_box, build_soft_cta, DISCLAIMER
from content_shared import *
from site_config import PAGES, BRAND

def ht_hero(h1, em, sub, eye="Bắt đầu từ đâu"):
    return build_hero(h1, em, sub, eyebrow=eye, dark=False)

@register("ht_hub")
def c(from_file):
    paths_data = [
        ("ht_chua_biet","🌫️","Tôi chưa biết mình gặp gì","Nhận diện tín hiệu cơ thể"),
        ("ht_trieu_chung_ro","🎯","Tôi có triệu chứng rõ","Phân luồng đến đúng hub"),
        ("ht_tu_cham","🌿","Tôi muốn tự chăm trước","Cẩm nang và checklist"),
        ("ht_o_xa","📍","Tôi ở xa Hà Nội","Điều kiện hỗ trợ từ xa"),
        ("ht_hoi_thay","🤝","Tôi đang hỏi thay người thân","Cách chuẩn bị đúng"),
        ("ht_quiz","🎯","Quiz tự soi thể trạng","12 câu · 5 phút · miễn phí"),
    ]
    cards_html = ""
    for key, icon, title, desc in paths_data:
        href = rel_path(from_file, key)
        cards_html += '<a href="' + href + '" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.6rem;margin-bottom:var(--s3);">' + icon + '</div><div class="card-title">' + title + '</div><p class="card-desc">' + desc + '</p><div class="card-link">Tìm hiểu →</div></a>'
    lh_href = rel_path(from_file, "lh_hub")
    quiz_href = rel_path(from_file, "ht_quiz")
    hero = ht_hero("Bắt đầu từ đâu —","tìm điểm khởi đầu phù hợp","Không phải ai cũng bắt đầu từ cùng một điểm. Trang này giúp bạn tìm đường đi đúng nhất.",eye="Tâm Đạo Y Quán")
    return hero + '<section class="section section--white"><div class="wrap"><div class="section-header section-header--center sr"><div class="eyebrow">6 lối vào</div><h2 class="section-title sr d1">Bạn đang ở tình huống nào?</h2></div><div class="hub-grid sr d1">' + cards_html + '</div><div style="text-align:center;margin-top:var(--s7);" class="sr d2"><p style="font-size:.9rem;color:var(--ink-3);margin-bottom:var(--s3);">Không chắc nên đi hướng nào? Nhắn Zalo mô tả ngắn — định hướng không áp lực.</p><div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;"><a href="' + lh_href + '" class="btn btn-secondary">Liên hệ &amp; Đặt lịch</a><a href="' + quiz_href + '" class="btn btn-ghost">Làm quiz 5 phút →</a></div></div></div></section>'

@register("ht_chua_biet")
def c(from_file):
    signals = [
        ("🌙","Giấc ngủ","Khó vào giấc, tỉnh giữa đêm, ngủ đủ vẫn mệt","bl_mat_ngu"),
        ("⚡","Năng lượng","Mệt mỏi kéo dài, không có sức dù đã nghỉ đủ","bl_met_moi"),
        ("🫁","Tiêu hóa","Hay đầy bụng, ăn không tiêu, đi cầu không đều","bl_tieu_hoa"),
        ("🧠","Căng thẳng","Lo âu dai dẳng, khó tập trung, dễ cáu","bl_stress"),
        ("🦴","Đau nhức","Đau khớp, đau lưng, tê bì tay chân","bl_dau_nhuc"),
        ("🌸","Phụ nữ","Bốc hỏa, kinh nguyệt không đều, kiệt sức","bl_phu_nu"),
    ]
    cards_html = ""
    for icon, cat, desc, bl_key in signals:
        href = rel_path(from_file, bl_key)
        cards_html += '<a href="' + href + '" class="card" style="text-decoration:none;color:inherit;padding:var(--s3) var(--s4);"><div style="font-size:1.4rem;margin-bottom:8px;">' + icon + '</div><div class="card-title" style="font-size:.9rem;">' + cat + '</div><p class="card-desc" style="font-size:.78rem;">' + desc + '</p></a>'
    quiz_href = rel_path(from_file, "ht_quiz")
    hero = ht_hero("Tôi chưa biết mình gặp gì —","nhận diện tín hiệu cơ thể","Không sao. Nhiều người đến với Tâm Đạo cũng bắt đầu từ điểm này — cảm giác gì đó không ổn nhưng chưa gọi được tên.")
    return hero + '<section class="section section--white"><div class="wrap"><div class="section-header sr"><div class="eyebrow">6 nhóm tín hiệu phổ biến nhất</div><h2 class="section-title sr d1">Cơ thể đang báo gì?</h2></div><div class="hub-grid hub-grid--2 sr d1">' + cards_html + '</div><div class="callout" style="margin-top:var(--s5);" ><p>Nếu triệu chứng rơi vào nhiều nhóm cùng lúc — đó thường là dấu hiệu mất cân bằng nhiều chiều. Làm quiz 5 phút để có gợi ý cụ thể hơn.</p></div><div style="margin-top:var(--s4);text-align:center;"><a href="' + quiz_href + '" class="btn btn-secondary">Làm quiz tự soi 5 phút →</a></div></div></section>'

@register("ht_trieu_chung_ro")
def c(from_file):
    items = [
        ("Mất ngủ · khó ngủ · tỉnh giữa đêm","bl_mat_ngu","dv_mat_ngu"),
        ("Mệt mỏi · không có sức · khí huyết kém","bl_met_moi","dv_met_moi"),
        ("Tiêu hóa kém · đầy bụng · Tỳ Vị yếu","bl_tieu_hoa","dv_tieu_hoa"),
        ("Căng thẳng · lo âu · stress mạn tính","bl_stress","dv_stress"),
        ("Phụ nữ trung niên · bốc hỏa · nội tiết","bl_phu_nu","dv_phu_nu"),
        ("Đau nhức cơ xương khớp · phong hàn thấp","bl_dau_nhuc","dv_dau_nhuc"),
    ]
    rows = ""
    for label, bl_key, dv_key in items:
        bl_href = rel_path(from_file, bl_key)
        dv_href = rel_path(from_file, dv_key)
        rows += '<div style="display:grid;grid-template-columns:1fr auto auto;gap:12px;align-items:center;padding:14px 20px;border-bottom:1px solid var(--cream-2);"><div style="font-size:.87rem;font-weight:500;color:var(--ink);">' + label + '</div><a href="' + bl_href + '" class="btn btn-ghost" style="font-size:.75rem;padding:7px 14px;">Hiểu bệnh</a><a href="' + dv_href + '" class="btn btn-outline" style="font-size:.75rem;padding:7px 14px;">Dịch vụ</a></div>'
    hero = ht_hero("Tôi đã có triệu chứng rõ —","tìm đúng lối vào","Biết mình đang gặp gì là lợi thế. Trang này phân luồng thẳng đến tài nguyên phù hợp nhất.")
    return hero + '<section class="section section--white"><div class="wrap-md"><div style="border:1px solid var(--cream-2);border-radius:var(--r-xl);overflow:hidden;" class="sr d1">' + rows + '</div></div></section>'

@register("ht_tu_cham")
def c(from_file):
    cn_href = rel_path(from_file, "cn_duong_sinh")
    tai_ve_href = rel_path(from_file, "cn_tai_ve")
    checklist_href = rel_path(from_file, "tn_checklist")
    hero = ht_hero("Tôi muốn tự chăm trước —","tài nguyên để bắt đầu","Chưa sẵn sàng đến khám ngay? Tốt thôi. Có nhiều điều bạn có thể làm để cơ thể bắt đầu đúng hướng.")
    return hero + '<section class="section section--white"><div class="wrap-md"><div class="hub-grid hub-grid--2 sr d1"><a href="' + cn_href + '" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.6rem;margin-bottom:var(--s3);">🌿</div><div class="card-title">Dưỡng sinh 4 trụ cột</div><p class="card-desc">Ăn–Ngủ–Vận động–Cảm xúc theo thể trạng. Không cần thuốc để bắt đầu.</p></a><a href="' + tai_ve_href + '" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.6rem;margin-bottom:var(--s3);">📗</div><div class="card-title">Cẩm nang PDF miễn phí</div><p class="card-desc">6 cẩm nang theo 6 vấn đề. Tải về và thực hành ngay.</p></a><a href="' + checklist_href + '" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.6rem;margin-bottom:var(--s3);">✅</div><div class="card-title">Checklist 7 ngày</div><p class="card-desc">4 thực hành nhỏ mỗi ngày. Ngủ đúng giờ, ăn đúng nhịp, thở, đi bộ.</p></a><div class="card" style="border-color:rgba(58,90,50,.2);background:var(--sage-lt);"><div style="font-size:1.6rem;margin-bottom:var(--s3);">⚠️</div><div class="card-title">Khi nào cần khám ngay</div><p class="card-desc">Triệu chứng kéo dài hơn 4 tuần, ảnh hưởng nhiều sinh hoạt, hoặc đi kèm sụt cân không rõ lý do — cần được đánh giá trực tiếp.</p></div></div></div></section>'

@register("ht_o_xa")
def c(from_file):
    dv_c3_href = rel_path(from_file, "dv_c3")
    zalo = BRAND["zalo"]
    hero = ht_hero("Tôi ở xa Hà Nội —","điều kiện và quy trình hỗ trợ từ xa","Tâm Đạo hỗ trợ từ xa với điều kiện phù hợp. Trang này giúp bạn biết trước.")
    return hero + '<section class="section section--white"><div class="wrap-md"><div class="callout callout--sage sr d1"><p><strong>Hỗ trợ từ xa phù hợp khi:</strong> Vấn đề ổn định, không cấp cứu. Có thể mô tả chi tiết. Chụp ảnh lưỡi rõ.</p></div><div class="prose sr d2" style="margin-top:var(--s4);"><h3>Quy trình</h3><ul><li>Nhắn Zalo mô tả tình trạng chi tiết</li><li>Gửi ảnh lưỡi đúng kỹ thuật (hướng dẫn sẽ được gửi)</li><li>Bác sĩ phân tích và trao đổi thêm qua Zalo</li><li>Nhận phác đồ và dưỡng sinh gửi về địa chỉ</li></ul><h3>Cách chụp ảnh lưỡi đúng</h3><ul><li>Ánh sáng tự nhiên hoặc đèn trắng</li><li>Chụp buổi sáng trước khi ăn uống</li><li>Thè lưỡi tự nhiên, không căng</li></ul></div><div style="margin-top:var(--s4);display:flex;gap:10px;flex-wrap:wrap;" class="sr d3"><a href="' + dv_c3_href + '" class="btn btn-secondary">Xem lộ trình C3 từ xa</a><a href="' + zalo + '" class="btn btn-outline" target="_blank">Nhắn Zalo trước →</a></div></div></section>'

@register("ht_hoi_thay")
def c(from_file):
    gia_dinh_href = rel_path(from_file, "about_gia_dinh")
    hero = ht_hero("Tôi đang hỏi thay người thân —","cách mô tả đúng và chuẩn bị","Bạn đang dành thời gian tìm hiểu cho người mình thương — điều đó không phải ai cũng làm.")
    return hero + '<section class="section section--white"><div class="wrap-md"><div class="prose sr d1"><h3>Thông tin cần có để mô tả đúng</h3><ul><li>Triệu chứng chính: bắt đầu từ khi nào, tần suất, ảnh hưởng sinh hoạt</li><li>Lịch sử điều trị: đã dùng thuốc gì, đã khám đâu</li><li>Lối sống: giờ ngủ, ăn uống, áp lực công việc</li><li>Mức độ sẵn sàng: người thân có đồng ý đến khám không</li></ul><h3>Khi đi cùng người thân đến khám</h3><ul><li>Mang theo đơn thuốc hoặc xét nghiệm hiện tại nếu có</li><li>Có thể ở lại trong buổi khám nếu người thân muốn</li><li>Ghi sẵn câu hỏi muốn hỏi bác sĩ trước khi đến</li></ul><h3>Khi nào nên đưa người thân đến khám</h3><p>Nếu triệu chứng kéo dài hơn 4 tuần, ảnh hưởng nhiều đến sinh hoạt, hoặc có sụt cân — nên đến để được đánh giá trực tiếp.</p></div><div style="margin-top:var(--s5);">' + zalo_cta_card_dark() + '</div><div style="margin-top:var(--s4);"><a href="' + gia_dinh_href + '" class="btn btn-ghost">Đọc về đồng hành cùng gia đình →</a></div></div></section>'

@register("ht_quiz")
def c(from_file):
    qs = [
        ("Bạn thường ngủ lúc mấy giờ?", ["Trước 22h","22–23h","23–0h","Sau 0h"]),
        ("Buổi sáng thức dậy bạn cảm thấy thế nào?", ["Tươi tỉnh","Ổn","Vẫn mệt","Rất mệt"]),
        ("Tiêu hóa của bạn như thế nào?", ["Tốt","Hay đầy bụng","Đi ngoài không đều","Hay ợ hơi"]),
        ("Mức độ mệt mỏi trong ngày?", ["Ít","Vừa phải","Hay mệt","Mệt liên tục"]),
        ("Bạn có hay lo lắng căng thẳng không?", ["Ít","Đôi khi","Thường xuyên","Gần như lúc nào"]),
        ("Tay chân của bạn thường như thế nào?", ["Ấm bình thường","Hơi lạnh","Lạnh","Hay tê bì"]),
    ]
    btn_s = "padding:8px 14px;border:1.5px solid var(--cream-2);border-radius:20px;font-size:.8rem;color:var(--ink-3);background:var(--white);cursor:pointer;"
    qs_html = ""
    for i, (q, opts) in enumerate(qs):
        btns = " ".join('<button style="' + btn_s + '">' + a + '</button>' for a in opts)
        qs_html += '<div style="border:1px solid var(--cream-2);border-radius:var(--r-md);overflow:hidden;margin-bottom:12px;"><div style="padding:14px 20px;background:var(--cream);font-size:.87rem;font-weight:500;color:var(--ink);">Câu ' + str(i+1) + ': ' + q + '</div><div style="padding:12px 20px;display:flex;flex-wrap:wrap;gap:8px;">' + btns + '</div></div>'
    zalo = BRAND["zalo"]
    cn_href = rel_path(from_file, "cn_hub")
    hero = ht_hero("Quiz tự soi thể trạng —","12 câu · 5 phút · miễn phí","Quiz giáo dục — gợi ý hướng đọc phù hợp. Không phải chẩn đoán bệnh.",eye="Quiz · Bắt đầu từ đâu")
    return hero + '<section class="section section--cream"><div class="wrap-md"><div class="callout" style="margin-bottom:var(--s5);"><p><strong>Lưu ý:</strong> Quiz mang tính giáo dục — gợi ý hướng đọc, không thay thế khám lâm sàng.</p></div><div id="quiz-questions" class="sr d1">' + qs_html + '</div><div style="background:var(--white);border:1px solid var(--cream-2);border-radius:var(--r-md);padding:var(--s4);margin-top:var(--s3);"><p style="font-size:.85rem;color:var(--ink-3);">Thêm 6 câu về lịch sử bệnh, cảm xúc, ăn uống. Hoàn thành để nhận gợi ý bài đọc phù hợp.</p><div style="margin-top:var(--s3);display:flex;gap:10px;flex-wrap:wrap;"><a href="' + zalo + '" class="btn btn-secondary" target="_blank">Nhắn Zalo được hỗ trợ thêm</a><a href="' + cn_href + '" class="btn btn-ghost">Xem cẩm nang theo chủ đề</a></div></div></div></section>'

@register("ht_so_do")
def c(from_file):
    nodes = [
        ("Chưa biết gặp gì","ht_chua_biet"),("Triệu chứng rõ","ht_trieu_chung_ro"),
        ("Muốn tự chăm","ht_tu_cham"),("Ở xa HN","ht_o_xa"),
        ("Hỏi thay người thân","ht_hoi_thay"),("Làm quiz","ht_quiz"),
    ]
    center_href = rel_path(from_file, "ht_hub")
    cards = "".join('<a href="' + rel_path(from_file,k) + '" class="card" style="text-decoration:none;color:inherit;text-align:center;padding:var(--s3);"><div style="font-size:.88rem;font-weight:600;color:var(--ink);">' + label + '</div></a>' for label,k in nodes)
    hero = ht_hero("Sơ đồ hành trình —","mọi lối vào một bản đồ","Nhìn toàn bộ cấu trúc website Tâm Đạo và tìm đường đi phù hợp nhất.")
    return hero + '<section class="section section--white"><div class="wrap-md"><div style="text-align:center;margin-bottom:var(--s5);" class="sr"><a href="' + center_href + '" style="display:inline-block;background:var(--ink);color:var(--cream);padding:16px 32px;border-radius:var(--r-lg);font-family:var(--f-serif);font-size:1.2rem;">🧭 Bắt đầu từ đâu?</a></div><div class="hub-grid sr d1" style="grid-template-columns:repeat(3,1fr);">' + cards + '</div></div></section>'

# ══ 5B: LIÊN HỆ ══════════════════════════════════════

def lh_hero(h1, em, sub):
    return build_hero(h1, em, sub, eyebrow="Liên hệ & Đặt lịch", dark=False)

@register("lh_hub")
def c(from_file):
    cards_data = [
        ("lh_dat_lich","📅","Đặt lịch khám","Liên hệ qua Zalo. Phản hồi 2–4 giờ.","Đặt lịch"),
        ("lh_truoc_khi_den","📋","Trước khi đến khám","10 điều nên biết. Chuẩn bị gì.","Đọc trước"),
        ("lh_co_so","📍","Địa chỉ 2 cơ sở","Cầu Giấy · Cầu Diễn · Hà Nội.","Xem địa chỉ"),
        ("lh_o_xa","🌐","Hỗ trợ từ xa","Ở tỉnh khác — xem điều kiện.","Xem điều kiện"),
        ("lh_faq","❓","Câu hỏi thường gặp","Chi phí, thời gian, phù hợp ai.","Xem FAQ"),
        ("lh_ban_do","🗺️","Bản đồ đường đi","Hướng dẫn đến 2 cơ sở.","Xem bản đồ"),
    ]
    cards = "".join('<a href="' + rel_path(from_file,k) + '" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.6rem;margin-bottom:var(--s3);">' + icon + '</div><div class="card-title">' + t + '</div><p class="card-desc">' + d + '</p><div class="card-link">' + lt + ' →</div></a>' for k,icon,t,d,lt in cards_data)
    zalo = BRAND["zalo"]
    phone = BRAND["phone"]
    hero = lh_hero("Liên hệ & Đặt lịch —","bước đầu không cần cam kết","Chỉ cần nhắn Zalo mô tả ngắn. Đội ngũ định hướng sơ bộ, không áp lực.")
    return hero + '<section class="section section--cream"><div class="wrap"><div style="background:var(--white);border:1px solid var(--cream-2);border-radius:var(--r-xl);padding:var(--s5) var(--s7);margin-bottom:var(--s7);display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:var(--s4);" class="sr"><div><div class="eyebrow" style="margin-bottom:8px;">Cách nhanh nhất</div><h2 style="font-family:var(--f-serif);font-size:1.4rem;font-weight:400;color:var(--ink);">Nhắn Zalo ' + phone + '</h2><p style="font-size:.85rem;color:var(--ink-3);">Mô tả ngắn tình trạng — phản hồi trong 2–4 giờ làm việc.</p></div><a href="' + zalo + '" class="btn btn-primary" target="_blank">📱 Nhắn Zalo ngay</a></div><div class="hub-grid sr d1">' + cards + '</div></div></section>'

@register("lh_dat_lich")
def c(from_file):
    zalo = BRAND["zalo"]
    phone = BRAND["phone"]
    truoc_href = rel_path(from_file, "lh_truoc_khi_den")
    steps = [
        ("Nhắn Zalo mô tả ngắn","Gửi Zalo " + phone + " — tên, tuổi, vấn đề chính. Mô tả càng cụ thể càng tốt."),
        ("Đội ngũ phản hồi trong 2–4h","Xác nhận lịch khám và gửi thông tin chuẩn bị."),
        ("Đến đúng giờ đã hẹn","Mang kết quả xét nghiệm hoặc đơn thuốc cũ nếu có."),
        ("Buổi khám 45–60 phút","Tứ chẩn đầy đủ, giải thích cơ chế, phác đồ cá nhân."),
    ]
    hero = lh_hero("Đặt lịch khám —","quy trình đơn giản","Bước đặt lịch bắt đầu từ một tin nhắn Zalo.")
    return hero + '<section class="section section--white"><div class="wrap-md">' + stepper_block(steps) + '<div style="margin-top:var(--s6);text-align:center;display:flex;gap:12px;justify-content:center;flex-wrap:wrap;" class="sr d2"><a href="' + zalo + '" class="btn btn-primary" target="_blank">📱 Nhắn Zalo ' + phone + '</a><a href="' + truoc_href + '" class="btn btn-ghost">Đọc trước khi đến →</a></div></div></section>'

@register("lh_truoc_khi_den")
def c(from_file):
    faqs = [
        ("Cần chuẩn bị gì?","Mang kết quả xét nghiệm hoặc đơn thuốc đang dùng. Ghi sẵn câu hỏi. Đến trước 5–10 phút."),
        ("Buổi khám đầu kéo dài bao lâu?","45–60 phút. Bác sĩ làm đủ tứ chẩn và giải thích cơ chế. Không có kiểu xem nhanh rồi kê đơn."),
        ("Đang uống thuốc Tây có cần dừng không?","Không — tiếp tục uống theo chỉ định. Cho bác sĩ biết đang dùng thuốc gì."),
        ("Chi phí buổi khám đầu là bao nhiêu?","Tùy loại dịch vụ. Nhắn Zalo để được tư vấn mức phù hợp."),
        ("Có thể đi cùng người thân không?","Có. Người thân có thể ở lại trong buổi khám."),
        ("Sau buổi khám tôi nhận được gì?","Phác đồ bằng văn bản, hướng dẫn dưỡng sinh và lịch tái khám. Không chỉ là đơn thuốc."),
    ]
    hero = lh_hero("Trước khi đến khám —","10 điều nên biết","Đọc trước để buổi khám hiệu quả hơn.")
    return hero + '<section class="section section--white"><div class="wrap-md">' + faq_block(faqs) + '</div></section>'

@register("lh_co_so")
def c(from_file):
    ban_do_href = rel_path(from_file, "lh_ban_do")
    addr1 = BRAND["address_1"]
    addr2 = BRAND["address_2"]
    phone = BRAND["phone"]
    hours = BRAND["hours"]
    hero = lh_hero("2 cơ sở tại Hà Nội —","nhỏ · yên · ấm","Hai địa điểm nhỏ, yên tĩnh, dễ đến tại Hà Nội.")
    return hero + '<section class="section section--white"><div class="wrap"><div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s5);" class="sr d1"><div class="card"><div class="eyebrow" style="margin-bottom:var(--s2);">Cơ sở 1</div><h3 style="font-family:var(--f-serif);font-size:1.3rem;font-weight:400;color:var(--ink);margin-bottom:var(--s3);">Trần Quốc Hoàn · Cầu Giấy</h3><div style="background:var(--cream-2);border-radius:var(--r-md);height:180px;display:flex;align-items:center;justify-content:center;color:var(--ink-4);font-size:.8rem;margin-bottom:var(--s3);">[Google Maps embed]</div><p style="font-size:.84rem;color:var(--ink-3);">📍 ' + addr1 + '<br>⏰ ' + hours + '<br>📱 ' + phone + '</p></div><div class="card"><div class="eyebrow eyebrow--sage" style="margin-bottom:var(--s2);">Cơ sở 2</div><h3 style="font-family:var(--f-serif);font-size:1.3rem;font-weight:400;color:var(--ink);margin-bottom:var(--s3);">Vinhomes Gardenia · Cầu Diễn</h3><div style="background:var(--cream-2);border-radius:var(--r-md);height:180px;display:flex;align-items:center;justify-content:center;color:var(--ink-4);font-size:.8rem;margin-bottom:var(--s3);">[Google Maps embed]</div><p style="font-size:.84rem;color:var(--ink-3);">📍 ' + addr2 + '<br>⏰ T2–T6: 8h–17h · T7: 8h–12h<br>📱 ' + phone + '</p></div></div><div style="margin-top:var(--s4);text-align:center;"><a href="' + ban_do_href + '" class="btn btn-ghost">Xem bản đồ đường đi →</a></div></div></section>'

@register("lh_quy_trinh")
def c(from_file):
    steps = [
        ("Nhắn Zalo mô tả sơ bộ","Tên, tuổi, vấn đề chính. Càng cụ thể càng tốt."),
        ("Phản hồi và xếp lịch","Đội ngũ phản hồi trong 2–4 giờ. Xác nhận lịch và gửi thông tin chuẩn bị."),
        ("Đến và khám","Buổi khám 45–60 phút. Tứ chẩn đầy đủ, không vội."),
        ("Nhận phác đồ và theo dõi","Phác đồ văn bản, dưỡng sinh cá nhân hóa, lịch tái khám rõ."),
    ]
    hero = lh_hero("Quy trình đặt lịch —","4 bước minh bạch","Không có bước nào bí ẩn. 4 bước rõ từ đầu.")
    return hero + '<section class="section section--white"><div class="wrap-md">' + stepper_block(steps) + '</div></section>'

@register("lh_o_xa")
def c(from_file):
    dv_c3_href = rel_path(from_file, "dv_c3")
    hero = lh_hero("Khách ở xa —","điều kiện và cách chuẩn bị","Hỗ trợ từ xa cho người ở tỉnh khác và Việt kiều.")
    return hero + '<section class="section section--white"><div class="wrap-md"><div class="callout callout--sage sr d1"><p><strong>Điều kiện:</strong> Vấn đề ổn định, không cấp cứu. Có thể mô tả chi tiết. Chụp ảnh lưỡi đúng kỹ thuật.</p></div><div class="prose sr d2" style="margin-top:var(--s4);"><h3>Cách chụp ảnh lưỡi đúng</h3><ul><li>Ánh sáng tự nhiên hoặc đèn trắng — không đèn vàng</li><li>Chụp buổi sáng trước khi ăn uống</li><li>Thè lưỡi tự nhiên, không căng</li><li>Ảnh rõ nét, thấy toàn bộ mặt lưỡi</li></ul></div><div style="margin-top:var(--s4);"><a href="' + dv_c3_href + '" class="btn btn-secondary">Xem lộ trình C3 từ xa →</a></div></div></section>'

@register("lh_faq")
def c(from_file):
    faqs = [
        ("Chi phí khám là bao nhiêu?","Chi phí tùy loại dịch vụ. Xem trang dịch vụ hoặc nhắn Zalo để được tư vấn cụ thể."),
        ("Ai phù hợp với Tâm Đạo?","Người có vấn đề sức khỏe mạn tính cần điều trị từ gốc và sẵn sàng thay đổi lối sống."),
        ("Điều trị kéo dài bao lâu?","Tùy thể bệnh. Giai đoạn đầu thường 1–3 tháng. Theo dõi dài hạn theo lộ trình riêng."),
        ("Có thể xem kết quả sau bao lâu?","Một số cải thiện có thể thấy sớm trong 2–3 tuần. Phục hồi thật sự từ gốc cần thời gian dài hơn."),
        ("Có phối hợp Tây y không?","Có. Tâm Đạo không khuyên dừng thuốc Tây y. Hai hướng bổ trợ nhau trong phần lớn trường hợp."),
    ]
    hero = lh_hero("Câu hỏi thực tế —","trước khi liên hệ","5 nhóm câu hỏi phổ biến nhất.")
    return hero + '<section class="section section--white"><div class="wrap-md">' + faq_block(faqs) + '</div></section>'

@register("lh_ban_do")
def c(from_file):
    co_so_href = rel_path(from_file, "lh_co_so")
    addr1 = BRAND["address_1"]
    addr2 = BRAND["address_2"]
    hero = lh_hero("Bản đồ đường đi —","2 cơ sở tại Hà Nội","Hướng dẫn chi tiết đến 2 địa điểm khám.")
    return hero + '<section class="section section--white"><div class="wrap"><div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s5);" class="sr d1"><div><div class="eyebrow" style="margin-bottom:var(--s2);">Cơ sở 1 · Cầu Giấy</div><div style="background:var(--cream-2);border-radius:var(--r-lg);height:280px;display:flex;align-items:center;justify-content:center;color:var(--ink-4);font-size:.85rem;">[Google Maps embed CS1]</div><div style="margin-top:var(--s3);font-size:.84rem;color:var(--ink-3);">📍 ' + addr1 + '</div></div><div><div class="eyebrow eyebrow--sage" style="margin-bottom:var(--s2);">Cơ sở 2 · Cầu Diễn</div><div style="background:var(--cream-2);border-radius:var(--r-lg);height:280px;display:flex;align-items:center;justify-content:center;color:var(--ink-4);font-size:.85rem;">[Google Maps embed CS2]</div><div style="margin-top:var(--s3);font-size:.84rem;color:var(--ink-3);">📍 ' + addr2 + '</div></div></div><div style="margin-top:var(--s4);text-align:center;"><a href="' + co_so_href + '" class="btn btn-ghost">Thông tin chi tiết 2 cơ sở →</a></div></div></section>'

# ══ 5C: TÀI NGUYÊN ════════════════════════════════════

def tn_hero(h1, em, sub):
    return build_hero(h1, em, sub, eyebrow="Tài nguyên miễn phí", dark=False)

@register("tn_hub")
def c(from_file):
    items = [
        ("ht_quiz","🎯","Quiz tự soi thể trạng","12 câu · 5 phút · gợi ý hướng đọc","Làm quiz"),
        ("tn_cam_nang","📗","Cẩm nang PDF theo vấn đề","6 PDF miễn phí không cần email","Tải về"),
        ("tn_theo_mua","🍃","Cẩm nang theo mùa","4 PDF cập nhật mỗi 3 tháng","Xem cẩm nang"),
        ("tn_checklist","✅","Checklist 7 ngày dưỡng sinh","4 thực hành nhỏ mỗi ngày","Tải checklist"),
        ("tn_workshop","🎙️","Workshop & Livestream","Buổi chia sẻ sức khỏe miễn phí","Xem lịch"),
        ("tn_wellness","🤝","Wellness Circle","Cộng đồng dưỡng sinh không bán hàng","Tham gia"),
    ]
    cards = "".join('<a href="' + rel_path(from_file,k) + '" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.6rem;margin-bottom:var(--s3);">' + icon + '</div><div class="card-title">' + t + '</div><p class="card-desc">' + d + '</p><div class="card-link">' + lt + ' →</div></a>' for k,icon,t,d,lt in items)
    hero = tn_hero("Tài nguyên miễn phí —","không cần đăng ký email","Quiz, cẩm nang PDF, checklist và cộng đồng — tất cả 0đ.")
    return hero + '<section class="section section--white"><div class="wrap"><div class="hub-grid sr d1">' + cards + '</div></div></section>'

@register("tn_cam_nang")
def c(from_file):
    pdfs = [
        ("🌙","Cẩm nang Mất ngủ","4 thể bệnh, dưỡng sinh và 7 nguyên tắc ngủ yên hơn.","cn_mat_ngu"),
        ("⚡","Cẩm nang Mệt mỏi","Khí huyết kém: nhận biết và phục hồi.","cn_met_moi"),
        ("🫁","Cẩm nang Tiêu hóa","Tỳ Vị yếu: nguyên tắc ăn và thực phẩm hỗ trợ.","cn_tieu_hoa"),
        ("🧠","Cẩm nang Stress","Can khí uất kết và 3 thực hành điều hòa.","cn_cang_thang"),
        ("🌸","Cẩm nang Phụ nữ","Thận âm hư và giai đoạn chuyển tiếp.","cn_phu_nu"),
        ("🦴","Cẩm nang Đau nhức","Khí huyết ngưng trệ và dưỡng sinh hỗ trợ.","cn_dau_nhuc"),
    ]
    cards = ""
    for icon, title, desc, cn_key in pdfs:
        cn_href = rel_path(from_file, cn_key)
        cards += '<div class="card"><div style="font-size:1.6rem;margin-bottom:var(--s3);">' + icon + '</div><div class="card-title">' + title + '</div><p class="card-desc">' + desc + '</p><div style="margin-top:var(--s3);display:flex;gap:8px;"><a href="#" class="btn btn-outline" style="font-size:.75rem;padding:7px 14px;">📥 Tải PDF</a><a href="' + cn_href + '" class="btn btn-ghost" style="font-size:.75rem;padding:7px 14px;">Đọc online</a></div></div>'
    hero = tn_hero("Cẩm nang PDF miễn phí —","6 chủ đề · tải ngay","6 cẩm nang YHCT. Không cần đăng ký email.")
    return hero + '<section class="section section--white"><div class="wrap"><div class="hub-grid sr d1">' + cards + '</div></div></section>'

for _key, _h1, _em, _sub in [
    ("tn_theo_mua","Cẩm nang theo mùa —","Xuân Hạ Thu Đông","4 cẩm nang mùa — sống theo nhịp thiên nhiên."),
    ("tn_checklist","Checklist 7 ngày —","thực hành dưỡng sinh","4 thực hành nhỏ mỗi ngày: ngủ, ăn, đi bộ, hơi thở."),
    ("tn_workshop","Workshop & Livestream —","chia sẻ sức khỏe miễn phí","Lịch buổi chia sẻ từ Thu Phong. Không bán hàng trong buổi."),
    ("tn_wellness","Wellness Circle —","cộng đồng dưỡng sinh","Nhóm nhỏ học và thực hành dưỡng sinh. Không phí."),
]:
    def _make_tn(key, h1, em, sub):
        def _c(from_file):
            hub_href = rel_path(from_file, "tn_hub")
            zalo = BRAND["zalo"]
            return tn_hero(h1, em, sub) + '<section class="section section--white"><div class="wrap-md"><div class="callout callout--sage sr d1"><p>Tài nguyên miễn phí — không cần đăng ký email. Nhắn Zalo để nhận hoặc tham gia nhóm.</p></div><div style="margin-top:var(--s5);display:flex;gap:12px;flex-wrap:wrap;" class="sr d2"><a href="' + zalo + '" class="btn btn-secondary" target="_blank">Nhắn Zalo để tham gia</a><a href="' + hub_href + '" class="btn btn-ghost">Xem thêm tài nguyên →</a></div></div></section>'
        return _c
    register(_key)(_make_tn(_key, _h1, _em, _sub))
