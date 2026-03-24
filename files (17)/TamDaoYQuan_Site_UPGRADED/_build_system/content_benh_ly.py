"""content_benh_ly.py — Cụm Bệnh Lý (16 trang)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_site import register, rel_path, build_hero, build_soft_cta
from content_shared import *
from site_config import BRAND

def bl_cta(from_file, dv_key=None):
    paths = []
    if dv_key: paths.append((dv_key,"🌿","Dịch vụ","Hỗ trợ điều trị phù hợp"))
    paths += [("cn_hub","📚","Cẩm nang","Đọc sâu hơn về cơ thể và dưỡng sinh"),("ht_hub","🧭","Bắt đầu","Tìm điểm khởi đầu phù hợp")]
    return build_soft_cta(from_file, paths[:3])

def _disease_hub(key, icon, h1, em, sub, yhhd, yhct, co_che, giai_doan, duong_sinh, co_do, dv_key):
    def c(from_file):
        gd_html = "".join(f'<div style="padding:var(--s4);border-bottom:1px solid var(--cream-2){"" if i==len(giai_doan)-1 else ""};"><div style="font-size:.72rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--gold);margin-bottom:6px;">Giai đoạn {i+1}</div><div style="font-weight:600;font-size:.87rem;color:var(--ink);margin-bottom:5px;">{t}</div><p style="font-size:.8rem;color:var(--ink-3);">{d}</p></div>' for i,(t,d) in enumerate(giai_doan))
        ds_html = "".join(f'<li>{x}</li>' for x in duong_sinh)
        cd_html = "".join(f'<li style="color:var(--red-mid);">{x}</li>' for x in co_do)
        return f'''{build_hero(h1, em, sub, eyebrow="Trung tâm Hiểu bệnh", dark=True)}
<section class="section section--white"><div class="wrap">
  <div style="display:grid;grid-template-columns:1fr 320px;gap:var(--s8);align-items:start;">
    <div>
      <h2 class="section-title sr d1" style="margin-bottom:var(--s5);">YHHĐ và YHCT nhìn thế nào</h2>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s4);margin-bottom:var(--s5);" class="sr d2">
        <div class="card"><div class="eyebrow" style="margin-bottom:8px;">Y học hiện đại</div><div class="prose"><p style="font-size:.84rem;">{yhhd}</p></div></div>
        <div class="card card--cream"><div class="eyebrow eyebrow--red" style="margin-bottom:8px;">Y học cổ truyền</div><div class="prose"><p style="font-size:.84rem;">{yhct}</p></div></div>
      </div>
      <div class="callout sr d2"><p><strong>Cơ chế YHCT:</strong> {co_che}</p></div>
      <h3 style="font-family:var(--f-serif);font-size:1.15rem;font-weight:400;color:var(--ink);margin:var(--s5) 0 var(--s3);" class="sr">Giai đoạn phục hồi</h3>
      <div style="border:1px solid var(--cream-2);border-radius:var(--r-lg);overflow:hidden;" class="sr d1">{gd_html}</div>
      <h3 style="font-family:var(--f-serif);font-size:1.15rem;font-weight:400;color:var(--ink);margin:var(--s5) 0 var(--s3);" class="sr">Dưỡng sinh hỗ trợ</h3>
      <ul style="display:flex;flex-direction:column;gap:8px;" class="sr d1">{ds_html}</ul>
      <div style="background:var(--red-lt);border:1px solid rgba(141,44,29,.2);border-radius:var(--r-md);padding:var(--s4);margin-top:var(--s5);" class="sr">
        <div class="eyebrow eyebrow--red" style="margin-bottom:8px;">⚠ Khi nào cần đi khám ngay</div>
        <ul style="display:flex;flex-direction:column;gap:6px;">{cd_html}</ul>
      </div>
    </div>
    <div class="sr d2">
      <div class="related-block" style="margin-bottom:var(--s4);">
        <div class="related-title">Đọc tiếp</div>
        <div class="related-links">
          <a href="{rel_path(from_file,dv_key)}">→ Dịch vụ hỗ trợ</a>
          <a href="{rel_path(from_file,"bl_hub")}">→ Hub Trung tâm Hiểu bệnh</a>
          <a href="{rel_path(from_file,"bl_hieu_cach")}">→ Cách Tâm Đạo nhìn bệnh</a>
          <a href="{rel_path(from_file,"bl_bat_dau")}">→ Bắt đầu từ đâu?</a>
        </div>
      </div>
      {zalo_cta_card_dark()}
    </div>
  </div>
</div></section>'''
    register(key)(c)

_disease_hub("bl_mat_ngu","🌙","Rối loạn giấc ngủ —","YHHĐ và YHCT song song","Mất ngủ không phải một bệnh — là triệu chứng của nhiều cơ chế khác nhau. Hiểu đúng mới điều trị đúng.",
    "Rối loạn giấc ngủ được phân loại gồm mất ngủ (insomnia), ngủ không sâu, rối loạn nhịp sinh học và ngủ ngáy/ngưng thở. YHHĐ thường tìm nguyên nhân nền: rối loạn lo âu, trầm cảm, bệnh tim mạch, hô hấp hoặc tác dụng phụ thuốc.",
    "YHCT phân biệt 4 thể mất ngủ chính theo tạng phủ: Tâm Thận bất giao, Can khí uất kết, Khí huyết hư và Đàm nhiệt nhiễu Tâm. Mỗi thể có biểu hiện đặc trưng và cần phác đồ riêng.",
    "Khi Tâm (tinh thần) không được nuôi dưỡng hoặc bị quấy rầy — Thần không được neo giữ vào Tâm — giấc ngủ bị rối loạn. Nguyên nhân có thể là Huyết hư, Âm hư nhiệt hoặc đàm hỏa.",
    [("Giai đoạn cấp tính","Mất ngủ mới xảy ra, liên quan sự kiện cụ thể. Điều chỉnh dưỡng sinh và stress management thường đủ."),
     ("Mạn tính dưới 6 tháng","Cần can thiệp hệ thống hơn — thuốc YHCT + dưỡng sinh + điều chỉnh nhịp sinh học."),
     ("Mạn tính trên 6 tháng","Cần lộ trình điều trị đầy đủ — biện chứng sâu, theo dõi sát và kiên nhẫn.")],
    ["Ngủ trước 23h đều đặn — không thể bù bằng ngủ muộn","Không điện thoại 30 phút trước ngủ","Thở bụng 5 phút trước giấc","Ăn tối nhẹ, trước 19h"],
    ["Mất ngủ kèm đau ngực hoặc khó thở","Mất ngủ kèm trầm cảm nặng hoặc có ý nghĩ tiêu cực","Mất ngủ sau chấn thương đầu"],
    "dv_mat_ngu")

_disease_hub("bl_tieu_hoa","🍃","Tiêu hóa chức năng —","Tỳ Vị và rối loạn tiêu hóa chức năng","Đầy bụng, ợ hơi, rối loạn phân mà xét nghiệm bình thường — đây là nhóm vấn đề tiêu hóa chức năng rất phổ biến.",
    "Rối loạn tiêu hóa chức năng (IBS, FD) là nhóm bệnh không tìm thấy tổn thương thực thể qua nội soi hoặc xét nghiệm. YHHĐ quản lý qua chế độ ăn, giảm stress và thuốc triệu chứng — thường là điều trị lâu dài không có điểm kết thúc.",
    "YHCT nhìn tiêu hóa chức năng qua trạng thái Tỳ Vị — tạng trung tâm của hấp thu và biến hóa. Tỳ Vị hư không chỉ gây tiêu hóa kém — mà ảnh hưởng năng lượng, giấc ngủ và cảm xúc. Điều trị tập trung kiện Tỳ, hòa Vị và điều chỉnh dưỡng sinh.",
    "Can khắc Tỳ là cơ chế quan trọng — stress làm Can khí uất, Can khí đè lên Tỳ Vị làm tiêu hóa kém hơn. Đây là lý do tiêu hóa thường xấu đi khi căng thẳng.",
    [("Giai đoạn cấp","Điều chỉnh ăn uống trước — tránh đồ lạnh, đồ sống, ăn đúng giờ."),
     ("Giai đoạn điều trị","Thuốc kiện Tỳ hòa Vị + dưỡng sinh ăn uống cụ thể."),
     ("Duy trì","Giữ thói quen ăn đúng và kiểm soát stress để không tái phát.")],
    ["Ăn ấm — Tỳ ưa ấm, ghét lạnh","Ăn đúng giờ — không bỏ bữa sáng","Ăn vừa no — không quá no","Đi bộ nhẹ sau ăn","Không ăn khi đang căng thẳng"],
    ["Sụt cân không rõ nguyên nhân","Đi ngoài ra máu hoặc phân đen","Đau bụng dữ dội đột ngột","Nuốt khó hoặc nghẹn"],
    "dv_tieu_hoa")

_disease_hub("bl_met_moi","⚡","Mệt mỏi & khí huyết kém —","hub bệnh lý Tâm Đạo Y Quán","Mệt dù ngủ đủ, uể oải không có sức — không phải lười biếng. Cơ thể đang thiếu điều gì đó.",
    "Mệt mỏi mạn tính (CFS) hay mệt mỏi không rõ nguyên nhân là nhóm triệu chứng YHHĐ thường loại trừ các bệnh nền trước (thiếu máu, suy giáp, tiểu đường, trầm cảm). Khi không tìm thấy bệnh — điều trị thường giới hạn ở quản lý triệu chứng.",
    "YHCT phân biệt 3 thể mệt mỏi: Khí hư (năng lượng sống suy), Huyết hư (dinh dưỡng tế bào kém) và Dương hư (nền nhiệt cơ thể thấp). Mỗi thể biểu hiện khác nhau và cần bổ dưỡng theo hướng riêng.",
    "Khí và Huyết là hai nguồn năng lượng cơ bản. Khi một trong hai thiếu hoặc không lưu thông — cơ thể không có đủ 'nhiên liệu' để vận hành. Phục hồi cần đủ thời gian và không thể đốt cháy giai đoạn.",
    [("Giai đoạn nhận biết","Phân biệt thể bệnh. Bắt đầu dưỡng sinh cơ bản."),
     ("Giai đoạn bổ dưỡng","Thuốc bổ khí/huyết/dương theo thể. Điều chỉnh ăn uống và giấc ngủ."),
     ("Duy trì kết quả","Giữ lối sống và theo dõi định kỳ.")],
    ["Ngủ trước 23h — không thay bằng ngủ bù","Ăn đủ bữa, không bỏ sáng","Vận động nhẹ đều đặn 20 phút","Tránh căng thẳng kéo dài"],
    ["Mệt kèm sụt cân nhanh","Mệt kèm khó thở hoặc đau ngực","Mệt kèm sốt kéo dài","Mệt đột ngột sau tai biến hoặc chấn thương"],
    "dv_met_moi")

_disease_hub("bl_stress","🌊","Stress và lo âu —","Can khí uất kết và TKTV","Lo âu, hồi hộp, ngực tức — không phải chỉ cần nghỉ ngơi thêm. Đây là trạng thái tạng phủ cần được điều hòa.",
    "Rối loạn lo âu là nhóm bệnh tâm lý phổ biến nhất. YHHĐ điều trị qua liệu pháp tâm lý (CBT), thuốc an thần hoặc thuốc chống trầm cảm. Nhiều người không muốn dùng thuốc tâm lý lâu dài — YHCT là hướng hỗ trợ thay thế hoặc bổ trợ.",
    "YHCT nhìn lo âu qua cơ chế Can khí uất kết (cảm xúc bị kìm nén làm Can khí tắc nghẽn) và Tâm khí hư/Tâm huyết hư (Thần không được nuôi dưỡng đủ). Điều trị tập trung sơ Can giải uất, dưỡng Tâm an Thần.",
    "Can ưa điều đạt, ghét uất kết. Khi cảm xúc bị kìm nén kéo dài — Can khí tắc, khí huyết không lưu thông. Điều trị không phải chỉ dùng thuốc an thần — mà cần điều hòa cơ chế gốc.",
    [("Giai đoạn nhẹ","Dưỡng sinh điều hòa cảm xúc + thực hành thở. Có thể cải thiện không cần thuốc."),
     ("Giai đoạn vừa","Thuốc YHCT sơ Can dưỡng Tâm + trị liệu + dưỡng sinh."),
     ("Giai đoạn phục hồi","Duy trì thực hành cảm xúc và lối sống. Giảm dần thuốc.")],
    ["Thở bụng sâu 5 phút mỗi ngày","Đi bộ buổi sáng đều đặn","Không kìm nén cảm xúc","Không caffeine sau 14h"],
    ["Lo âu kèm đau ngực dữ dội","Lo âu kèm ý nghĩ tự làm hại","Lo âu kèm triệu chứng loạn thần"],
    "dv_stress")

_disease_hub("bl_phu_nu","💗","Phụ nữ trung niên & nội tiết —","Thận âm hư và giai đoạn chuyển tiếp","Bốc hỏa, mệt kiệt, kinh nguyệt thay đổi, mất ngủ — giai đoạn chuyển tiếp cần được hiểu đúng để chăm đúng.",
    "Tiền mãn kinh và mãn kinh là giai đoạn suy giảm estrogen và progesterone. YHHĐ có thể xem xét liệu pháp thay thế hormone (HRT), nhưng không phải ai cũng phù hợp hoặc muốn dùng.",
    "YHCT nhìn giai đoạn này qua trạng thái Thận âm hư — nền âm suy giảm, dương không được kềm chế sinh ra hư nhiệt. Điều trị tập trung dưỡng Thận âm, điều hòa Can khí và xây dưỡng sinh đặc thù.",
    "Thận tinh tự nhiên giảm dần từ khoảng 35 tuổi — quá trình này tăng tốc trong giai đoạn tiền mãn kinh. Thận âm hư làm mất đi phần 'mát' cân bằng, dẫn đến hư nhiệt.",
    [("Tiền mãn kinh","Kinh nguyệt bắt đầu thay đổi. Có thể điều chỉnh sớm bằng dưỡng sinh."),
     ("Giai đoạn chuyển tiếp","Triệu chứng rõ hơn — cần điều trị có lộ trình."),
     ("Sau mãn kinh","Duy trì dưỡng sinh và kiểm tra định kỳ.")],
    ["Thực phẩm dưỡng Thận âm: mè đen, đậu đen, cá","Ngủ đủ, ngủ đúng giờ — Thận cần đêm để phục hồi","Tập nhẹ: yoga, đi bộ","Hạn chế rượu bia, thức ăn cay nóng"],
    ["Xuất huyết bất thường hoặc sau mãn kinh","Đau vùng chậu không rõ nguyên nhân","Sụt cân đột ngột"],
    "dv_phu_nu")

_disease_hub("bl_dau_nhuc","🦴","Đau nhức cơ xương khớp —","khí huyết ngưng trệ và phong hàn thấp","Đau vai gáy, đau lưng, đau gối mạn tính — cơ chế YHCT và YHHĐ nhìn từ hai góc độ khác nhau.",
    "YHHĐ tiếp cận đau nhức qua chẩn đoán hình ảnh (X-quang, MRI), xét nghiệm viêm và điều trị bằng giảm đau, NSAID, vật lý trị liệu. Với đau mạn tính, điều trị Tây y thường tập trung kiểm soát triệu chứng.",
    "YHCT nhìn đau nhức qua cơ chế 'thông thì không đau, tắc thì đau'. Khi khí huyết không lưu thông — đau xuất hiện. Nguyên nhân tắc: phong hàn thấp xâm nhập, khí huyết hư hoặc chấn thương làm ứ huyết.",
    "Phong hàn thấp tý là thể đau do môi trường: gió, lạnh, ẩm xâm nhập vào kinh lạc. Điều trị gồm khu phong tán hàn, trừ thấp thông lạc — kết hợp thuốc và trị liệu.",
    [("Giai đoạn cấp","Nghỉ ngơi, giữ ấm, trị liệu hỗ trợ giảm đau."),
     ("Giai đoạn mạn tính","Điều trị kết hợp thuốc YHCT + châm cứu + dưỡng sinh vận động."),
     ("Duy trì","Giữ vận động nhẹ đều đặn, tránh tác nhân gây đau.")],
    ["Giữ ấm vùng đau — tránh gió lạnh trực tiếp","Không ngồi yên quá 1 giờ","Stretching buổi sáng nhẹ","Ăn thực phẩm chống viêm: gừng, nghệ"],
    ["Đau kèm tê yếu chi rõ","Đau dữ dội sau chấn thương","Đau kèm sốt hoặc sưng khớp đỏ","Đau đêm không giảm dù nghỉ ngơi"],
    "dv_dau_nhuc")

@register("bl_hub")
def c(from_file):
    hubs = [("bl_mat_ngu","🌙","Rối loạn giấc ngủ","Mất ngủ, ngủ không sâu, hay tỉnh đêm"),
            ("bl_tieu_hoa","🍃","Tiêu hóa chức năng","Đầy bụng, ợ hơi, rối loạn phân"),
            ("bl_met_moi","⚡","Mệt mỏi & Khí huyết","Mệt mạn tính, khí huyết hư"),
            ("bl_stress","🌊","Stress & Lo âu","Can khí uất kết, TKTV"),
            ("bl_phu_nu","💗","Phụ nữ trung niên","Thận âm hư, bốc hỏa, nội tiết"),
            ("bl_dau_nhuc","🦴","Đau nhức cơ xương khớp","Phong hàn thấp tý, khí huyết ngưng")]
    cards = "".join(f'<a href="{rel_path(from_file,k)}" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.5rem;margin-bottom:10px;">{icon}</div><div class="card-title">{title}</div><p class="card-desc">{desc}</p><div class="card-link">Tìm hiểu →</div></a>' for k,icon,title,desc in hubs)
    congs = [("bl_trieu_chung","🩺","Tìm theo triệu chứng"),("bl_hanh_trinh","🗺️","Hành trình bệnh"),("bl_bat_dau","🧭","Tôi bắt đầu từ đâu?"),("bl_hieu_cach","🔍","Cách Tâm Đạo nhìn bệnh")]
    cong_html = "".join(f'<a href="{rel_path(from_file,k)}" style="display:flex;align-items:center;gap:10px;padding:14px 16px;background:var(--white);border:1px solid var(--cream-2);border-radius:var(--r-sm);font-size:.84rem;color:var(--ink-2);text-decoration:none;">{icon} {t}</a>' for k,icon,t in congs)
    return f'''{build_hero("Trung tâm Hiểu bệnh —","YHHĐ và YHCT song song","Không phải để bán dịch vụ — để anh/chị hiểu đúng hơn về vấn đề đang gặp. Dưới nhiều lăng kính.", eyebrow="Trung tâm Hiểu bệnh", dark=True)}
<section class="section section--white"><div class="wrap">
  <div class="section-header section-header--center"><div class="eyebrow sr">6 disease hubs</div><h2 class="section-title sr d1">Chọn vấn đề đang gặp</h2></div>
  <div class="hub-grid sr d1">{cards}</div>
  <div style="margin-top:var(--s7);"><div class="eyebrow sr" style="margin-bottom:var(--s4);">Hoặc vào từ đây</div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;" class="sr d1">{cong_html}</div></div>
  <div style="margin-top:var(--s4);">{DISCLAIMER}</div>
</div></section>'''

@register("bl_trieu_chung")
def c(from_file):
    chips = [("🌙","Khó ngủ / tỉnh đêm","bl_mat_ngu"),("⚡","Mệt mỏi không rõ","bl_met_moi"),("🍃","Đầy bụng / ợ hơi","bl_tieu_hoa"),("🌊","Lo âu / hồi hộp","bl_stress"),("💗","Bốc hỏa / bất thường kinh","bl_phu_nu"),("🦴","Đau nhức cơ khớp","bl_dau_nhuc")]
    chip_html = "".join(f'<a href="{rel_path(from_file,k)}" style="display:flex;align-items:center;gap:10px;padding:16px 20px;background:var(--white);border:1px solid var(--cream-2);border-radius:40px;font-size:.87rem;color:var(--ink-2);text-decoration:none;font-weight:500;transition:all .2s;">{icon} {t}</a>' for icon,t,k in chips)
    return f'''{build_hero("Tìm theo triệu chứng —","bắt đầu từ điều bạn đang cảm thấy","Không cần biết tên bệnh trước. Chọn biểu hiện gần nhất — chúng tôi dẫn bạn đến đúng hub.", eyebrow="Trung tâm Hiểu bệnh", dark=True)}
<section class="section section--white"><div class="wrap">
  <div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin:var(--s6) 0;" class="sr d1">{chip_html}</div>
  <div style="text-align:center;margin-top:var(--s4);font-size:.84rem;color:var(--ink-4);">Không thấy triệu chứng của mình? <a href="{rel_path(from_file,'ht_quiz')}" style="color:var(--red);">Làm quiz tự soi →</a></div>
</div></section>'''

@register("bl_hanh_trinh")
def c(from_file):
    stages = [("Chưa nhận ra","Cơ thể có tín hiệu nhưng bạn chưa để ý. Mệt, ngủ kém, đầy bụng... bình thường hóa."),
              ("Nhận ra và tìm hiểu","Bắt đầu tìm kiếm thông tin. Giai đoạn đang ở trang này."),
              ("Bắt đầu điều trị","Khám, biện chứng, nhận phác đồ. Cần kiên nhẫn."),
              ("Theo dõi và điều chỉnh","Cơ thể phục hồi không đều tuyến tính. Điều chỉnh phác đồ theo phản ứng thực tế."),
              ("Ổn định và duy trì","Triệu chứng giảm. Chuyển sang dưỡng sinh và theo dõi định kỳ."),]
    return f'''{build_hero("Hành trình bệnh —","từ triệu chứng đến phục hồi","5 giai đoạn — bạn đang ở giai đoạn nào? Biết vị trí giúp chọn bước đúng tiếp theo.", eyebrow="Trung tâm Hiểu bệnh", dark=True)}
<section class="section section--white"><div class="wrap-md">
  {stepper_block(stages)}
  <div style="text-align:center;margin-top:var(--s5);"><a href="{rel_path(from_file,'bl_bat_dau')}" class="btn btn-secondary">Bắt đầu từ đâu? →</a></div>
</div></section>'''

@register("bl_bat_dau")
def c(from_file):
    paths = [("bl_trieu_chung","🩺","Tôi biết triệu chứng","Chọn từ danh sách biểu hiện quen thuộc"),
             ("ht_quiz","🎯","Tôi muốn làm quiz","12 câu tự soi — gợi ý hướng đọc phù hợp"),
             ("bl_hub","🔬","Tôi muốn xem tổng quan","Xem toàn bộ 6 disease hubs trước"),
             ("lh_hub","💬","Tôi muốn hỏi trực tiếp","Nhắn Zalo — định hướng sơ bộ không áp lực"),]
    cards = "".join(f'<a href="{rel_path(from_file,k)}" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.3rem;margin-bottom:12px;">{icon}</div><div class="card-title">{t}</div><p class="card-desc">{d}</p></a>' for k,icon,t,d in paths)
    return f'''{build_hero("Tôi bắt đầu từ đâu? —","tìm đúng lối vào","4 lối vào khác nhau — chọn cái gần nhất với bạn lúc này.", eyebrow="Trung tâm Hiểu bệnh", dark=True)}
<section class="section section--cream"><div class="wrap">
  <div class="hub-grid hub-grid--4 sr d1">{cards}</div>
</div></section>'''

for _key, _h1, _em, _sub, _body in [
    ("bl_tam_dao_ho_tro","Tâm Đạo hỗ trợ ở","giai đoạn nào","Ranh giới vai trò của YHCT trong từng giai đoạn — không phải lúc nào cũng phù hợp.",
     '<div class="prose"><p>YHCT không thay thế YHHĐ trong cấp cứu hoặc điều trị bệnh nặng cần phẫu thuật. Vai trò YHCT mạnh nhất ở giai đoạn phục hồi, dưỡng sinh và quản lý mạn tính dài hạn.</p><h3>Phù hợp</h3><ul><li>Phục hồi sau điều trị Tây y</li><li>Vấn đề chức năng không tìm thấy tổn thương thực thể</li><li>Quản lý bệnh mạn tính dài hạn</li><li>Dưỡng sinh và phòng bệnh</li></ul><h3>Cần Tây y trước</h3><ul><li>Cấp cứu và bệnh nặng cấp tính</li><li>Cần phẫu thuật</li><li>Ung thư giai đoạn điều trị chính</li></ul></div>'),
    ("bl_hieu_cach","Hiểu cách Tâm Đạo","nhìn bệnh","6 trục lâm sàng — cách Tâm Đạo tiếp cận mỗi ca bệnh.",
     '<div class="prose"><h3>1. Biện chứng luận trị</h3><p>Mỗi người là một thể bệnh riêng. Không dùng cùng phác đồ cho hai người có triệu chứng giống nhau.</p><h3>2. Nhìn toàn thân — không chỉ triệu chứng</h3><p>Triệu chứng là biểu hiện, không phải gốc bệnh. Tìm cơ chế tạng phủ bên dưới.</p><h3>3. Dưỡng sinh là nền không thể bỏ</h3><p>Thuốc hỗ trợ phục hồi — nhưng lối sống mới giữ được kết quả lâu dài.</p><h3>4. Giải thích là một phần của điều trị</h3><p>Người bệnh hiểu cơ thể mình mới tự duy trì được kết quả sau điều trị.</p><h3>5. Kiên nhẫn với nhịp phục hồi tự nhiên</h3><p>Phục hồi thật sự cần thời gian. Không đốt cháy giai đoạn.</p><h3>6. Phối hợp Đông-Tây y có trách nhiệm</h3><p>YHHĐ và YHCT bổ trợ nhau — không cạnh tranh, không phủ nhận.</p></div>'),
    ("bl_giai_phap","Giải pháp điều trị —","YHHĐ, YHCT và dưỡng sinh","Ba hướng tiếp cận — không mâu thuẫn, bổ trợ nhau ở những giai đoạn khác nhau.",
     '<div style="display:flex;flex-direction:column;gap:0;border:1px solid var(--cream-2);border-radius:var(--r-lg);overflow:hidden;"><div style="padding:var(--s5);border-bottom:1px solid var(--cream-2);"><div class="eyebrow" style="margin-bottom:8px;">Y học hiện đại</div><p style="font-size:.85rem;color:var(--ink-3);">Mạnh nhất trong chẩn đoán, cấp cứu và điều trị bệnh nặng cấp tính. Cung cấp nền tảng khoa học và xét nghiệm.</p></div><div style="padding:var(--s5);border-bottom:1px solid var(--cream-2);background:var(--pale);"><div class="eyebrow eyebrow--red" style="margin-bottom:8px;">Y học cổ truyền</div><p style="font-size:.85rem;color:var(--ink-3);">Mạnh nhất trong phục hồi, quản lý mạn tính và cá nhân hóa điều trị. Biện chứng luận trị giúp điều trị đúng thể bệnh.</p></div><div style="padding:var(--s5);"><div class="eyebrow eyebrow--sage" style="margin-bottom:8px;">Dưỡng sinh</div><p style="font-size:.85rem;color:var(--ink-3);">Nền tảng bắt buộc để giữ kết quả lâu dài. Ăn–Ngủ–Vận động–Cảm xúc theo thể trạng — không phải lời khuyên chung chung.</p></div></div>'),
    ("bl_phuc_hoi","Từ bệnh đến phục hồi —","4 trụ cột phục hồi toàn diện","Phục hồi bền vững không đến từ thuốc đơn thuần — 4 trụ cột cần song hành.",
     '<div class="hub-grid hub-grid--4"><div class="card"><div style="font-size:1.5rem;margin-bottom:var(--s2);">💊</div><div class="card-title">Điều trị đúng thể</div><p class="card-desc">Thuốc YHCT theo biện chứng — không phải theo tên bệnh.</p></div><div class="card"><div style="font-size:1.5rem;margin-bottom:var(--s2);">🍵</div><div class="card-title">Dưỡng sinh cá nhân</div><p class="card-desc">Ăn–Ngủ–Vận động–Cảm xúc theo thể trạng riêng.</p></div><div class="card"><div style="font-size:1.5rem;margin-bottom:var(--s2);">⏰</div><div class="card-title">Đủ thời gian</div><p class="card-desc">Phục hồi không tuyến tính — cần kiên nhẫn với nhịp của cơ thể.</p></div><div class="card"><div style="font-size:1.5rem;margin-bottom:var(--s2);">🔄</div><div class="card-title">Theo dõi và điều chỉnh</div><p class="card-desc">Phác đồ cần điều chỉnh theo phản ứng thực tế của cơ thể.</p></div></div>'),
    ("bl_xet_nghiem","Xét nghiệm và chẩn đoán —","khi nào cần và hiểu kết quả","Hướng dẫn hiểu kết quả xét nghiệm liên quan các vấn đề phổ biến — và khi nào cần làm.",
     '<div class="prose"><h3>Khi nào cần xét nghiệm</h3><ul><li>Triệu chứng kéo dài trên 4 tuần không cải thiện</li><li>Có cờ đỏ: sụt cân, sốt kéo dài, đau dữ dội</li><li>Trước khi bắt đầu điều trị YHCT toàn diện</li></ul><h3>Các xét nghiệm thường liên quan</h3><ul><li>Công thức máu: phát hiện thiếu máu (Huyết hư)</li><li>Chức năng tuyến giáp: nguyên nhân mệt mỏi và rối loạn nhịp tim</li><li>Đường huyết: ảnh hưởng đến năng lượng và giấc ngủ</li><li>Nội tiết tố: phụ nữ trung niên cần theo dõi FSH, estradiol</li></ul><p>Kết quả xét nghiệm bình thường không có nghĩa là không có vấn đề — YHCT có thể tiếp cận được ở tầng chức năng khi tầng thực thể chưa tổn thương.</p></div>'),
    ("bl_hoi_dap","Câu hỏi thường gặp —","bệnh lý và YHCT","12 câu hỏi thực tế nhất từ người đang tìm hiểu về bệnh và YHCT.",
     '<div class="faq-list">' + "".join(f'<div class="faq-item"><button class="faq-question">{q}<span class="faq-icon">+</span></button><div class="faq-answer"><p>{a}</p></div></div>' for q,a in [
        ("YHCT có chữa được bệnh mạn tính không?","YHCT không 'chữa khỏi' theo nghĩa dứt điểm, nhưng có thể cải thiện đáng kể chất lượng sống và kiểm soát triệu chứng lâu dài — đặc biệt với bệnh chức năng và mạn tính."),
        ("Tôi đang dùng thuốc Tây có dùng thêm YHCT được không?","Phần lớn là được — nhưng cần thông báo cho bác sĩ YHCT biết đang dùng thuốc gì để tránh tương tác. Không tự ý dừng thuốc Tây khi chưa có chỉ định."),
        ("YHCT mất bao lâu để thấy hiệu quả?","Tùy thể bệnh và giai đoạn. Vấn đề cấp có thể thấy sau 1–2 tuần. Bệnh mạn tính thường cần 1–3 tháng mới đánh giá được tiến triển."),
        ("Thuốc YHCT có tác dụng phụ không?","Thuốc YHCT đúng thể bệnh, đúng liều thường ít tác dụng phụ hơn thuốc tổng hợp. Nhưng dùng sai thể hoặc sai liều có thể gây vấn đề. Cần kê đơn từ người có chuyên môn."),
        ("Xét nghiệm bình thường nhưng vẫn mệt — YHCT có thể giúp không?","Đây là nhóm người YHCT có thể hỗ trợ tốt. Khi tầng thực thể chưa tổn thương nhưng tầng chức năng đã có vấn đề — YHCT tiếp cận được ở tầng đó."),
     ]) + '</div>'),
]:
    def _make(body):
        def _c(from_file):
            return f'''{build_hero(_h1, _em, _sub, eyebrow="Trung tâm Hiểu bệnh", dark=True)}
<section class="section section--white"><div class="wrap-md">{body}</div></section>'''
        return _c
    register(_key)(_make(_body))
