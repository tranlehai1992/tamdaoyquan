"""
content_homepage.py — Nội dung Trang Chủ
Homepage = super-hub điều hướng cấp hệ thống
12 blocks: Hero → 4 điểm khác biệt → 4 cửa vào → Bắt đầu → Dịch vụ →
Tìm theo vấn đề → Hiểu bệnh → Cẩm nang → Tài nguyên → Thu Phong → Quy trình → Cơ sở
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_site import register, rel_path, build_footer, build_soft_cta, BRAND
from site_config import PAGES

SVG = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">{d}</svg>'
ARROW = SVG('<polyline points="9,18 15,12 9,6"/>')
CHECK = SVG('<polyline points="20,6 9,12 4,9"/>')


def b08_cards(from_file):
    """Cẩm nang grid for B08 block"""
    items = [
        (rel_path(from_file,"cn_van_de"),"📌","Theo vấn đề đang gặp","Mất ngủ · tiêu hóa · mệt mỏi · stress · đau nhức · phụ nữ"),
        (rel_path(from_file,"cn_duong_sinh"),"🌱","Dưỡng sinh 4 trụ cột","Ăn–Ngủ–Vận động–Cảm xúc cá nhân hóa theo thể trạng"),
        (rel_path(from_file,"cn_theo_mua"),"🍂","Dưỡng sinh theo mùa","Xuân/Hạ/Thu/Đông — sống theo nhịp thiên nhiên"),
    ]
    ARROW_S = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:11px;height:11px;"><polyline points="9,18 15,12 9,6"/></svg>'
    parts = []
    for h, icon, title, desc in items:
        parts.append('<a href="' + h + '" class="card" style="text-decoration:none;color:inherit;"><div style="font-size:1.6rem;margin-bottom:var(--s3);">' + icon + '</div><div class="card-title">' + title + '</div><p class="card-desc">' + desc + '</p><div class="card-link">Đọc tiếp ' + ARROW_S + '</div></a>')
    return "".join(parts)

@register("index")
def content_index(from_file):
    LOGO_B64 = open(Path(__file__).parent / "logo_b64.txt").read().strip()

    def L(key, text=None):
        h = rel_path(from_file, key)
        t = text or PAGES[key]["title"].split(" – ")[0][:40]
        return h, t

    # resolve all hrefs
    dv_href, _ = L("dv_hub")
    ht_href, _ = L("ht_hub")
    tp_href, _ = L("about_thu_phong")
    about_href, _ = L("about_hub")
    bl_href, _ = L("bl_hub")
    cn_href, _ = L("cn_hub")
    lh_href, _ = L("lh_hub")
    quiz_href, _ = L("ht_quiz")
    qr_href, _ = L("about_quy_trinh")
    tl_href, _ = L("dv_tri_lieu")
    ds_href, _ = L("dv_duong_sinh")
    tvd_href, _ = L("dv_theo_van_de")
    mn_href, _ = L("bl_mat_ngu")
    met_href, _ = L("bl_met_moi")
    th_href, _ = L("bl_tieu_hoa")
    st_href, _ = L("bl_stress")
    pn_href, _ = L("bl_phu_nu")
    dn_href, _ = L("bl_dau_nhuc")
    bl_tc_href, _ = L("bl_trieu_chung")
    cn_duong_href, _ = L("cn_duong_sinh")
    cn_hieu_href, _ = L("cn_mat_ngu_pillar")
    cn_mua_href, _ = L("cn_theo_mua")
    tv_href, _ = L("tn_hub")
    cn_tv_href, _ = L("cn_tai_ve")
    ck_href, _ = L("tn_checklist")
    ws_href, _ = L("tn_wellness")
    co_so_href, _ = L("lh_co_so")
    oxa_href, _ = L("ht_o_xa")
    lh_oxa_href, _ = L("lh_o_xa")

    return f"""
<!-- ═══ HERO ═══ -->
<section class="page-hero" style="min-height:100vh;display:flex;align-items:center;padding-top:68px;" aria-labelledby="hero-h1">
  <div style="position:absolute;inset:0;background:radial-gradient(ellipse 80% 70% at 70% 30%,rgba(184,135,42,.09),transparent 60%),radial-gradient(ellipse 50% 60% at 20% 80%,rgba(141,44,29,.12),transparent 60%);pointer-events:none;"></div>
  <div style="position:absolute;right:5%;top:50%;transform:translateY(-50%);font-family:var(--f-serif);font-size:clamp(80px,14vw,180px);color:rgba(184,135,42,.04);line-height:1;writing-mode:vertical-rl;pointer-events:none;user-select:none;">心道醫館</div>
  <div class="wrap" style="position:relative;z-index:1;width:100%;">
    <div style="display:grid;grid-template-columns:1fr 420px;gap:var(--s8);align-items:center;padding:var(--s8) 0;">
      <div>
        <div class="eyebrow sr" style="color:rgba(184,135,42,.65);">Tâm Đạo Y Quán · 心道醫館</div>
        <h1 class="sr d1" id="hero-h1" style="font-family:var(--f-serif);font-size:clamp(2rem,4vw,3.2rem);font-weight:400;line-height:1.15;color:var(--cream);margin:var(--s3) 0 var(--s4);">
          Điều trị không bắt đầu từ thuốc.<br>Mà bắt đầu từ <em style="font-style:italic;color:var(--gold-lt);">hiểu đúng.</em>
        </h1>
        <p class="sr d2" style="font-size:.97rem;color:rgba(239,231,212,.62);line-height:1.75;max-width:500px;margin-bottom:var(--s6);">
          <strong style="color:rgba(239,231,212,.85);">TÂM ĐẠO Y QUÁN</strong> là mô hình y học cổ truyền cá nhân hóa tại Hà Nội —
          biện chứng luận trị, dưỡng sinh 4 trụ cột, đồng hành dài hạn.
          Mỗi người được nhìn như một cơ thể riêng.
        </p>
        <div class="sr d3" style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:var(--s7);">
          <a href="{dv_href}" class="btn btn-secondary">Xem dịch vụ phù hợp</a>
          <a href="{ht_href}" class="btn btn-ink-inv">Bắt đầu từ đâu</a>
          <a href="{tp_href}" class="btn btn-ink-inv">Tìm hiểu Thu Phong</a>
        </div>
        <div class="sr d4" style="display:flex;flex-wrap:wrap;gap:20px;padding-top:var(--s5);border-top:1px solid rgba(239,231,212,.1);">
          <div style="display:flex;align-items:center;gap:8px;font-size:.75rem;color:rgba(239,231,212,.42);">{SVG('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>')} Biện chứng luận trị — mỗi người một thể bệnh</div>
          <div style="display:flex;align-items:center;gap:8px;font-size:.75rem;color:rgba(239,231,212,.42);">{SVG('<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22,4 12,14.01 9,11.01"/>')} Dưỡng sinh là gốc · Thuốc là trợ lực</div>
          <div style="display:flex;align-items:center;gap:8px;font-size:.75rem;color:rgba(239,231,212,.42);">{SVG('<circle cx="12" cy="12" r="10"/><polyline points="12,6 12,12 16,14"/>')} Đồng hành sau khám — không bỏ rơi</div>
        </div>
      </div>
      <div class="sr d2" style="background:rgba(239,231,212,.05);border:1px solid rgba(239,231,212,.1);border-radius:16px;padding:var(--s5);backdrop-filter:blur(6px);">
        <div style="font-size:.63rem;font-weight:600;color:rgba(184,135,42,.6);letter-spacing:.12em;text-transform:uppercase;margin-bottom:var(--s4);">Tôi muốn vào từ đây</div>
        <div style="display:flex;flex-direction:column;gap:8px;">
          <a href="{about_href}" style="display:flex;align-items:center;gap:14px;padding:14px 16px;border-radius:10px;background:rgba(239,231,212,.04);border:1.5px solid rgba(239,231,212,.1);color:var(--cream);text-decoration:none;transition:all .22s;" onmouseover="this.style.background='rgba(239,231,212,.09)';this.style.borderColor='rgba(184,135,42,.3)'" onmouseout="this.style.background='rgba(239,231,212,.04)';this.style.borderColor='rgba(239,231,212,.1)'">
            <div style="font-size:1.3rem;width:36px;height:36px;background:rgba(184,135,42,.1);border-radius:8px;display:flex;align-items:center;justify-content:center;flex-shrink:0;">🏛️</div>
            <div><div style="font-size:.83rem;font-weight:500;">Hiểu Tâm Đạo là nơi gì</div><div style="font-size:.72rem;color:rgba(239,231,212,.4);margin-top:2px;">Triết lý · Thu Phong · Phương pháp</div></div>
          </a>
          <a href="{dv_href}" style="display:flex;align-items:center;gap:14px;padding:14px 16px;border-radius:10px;background:rgba(239,231,212,.04);border:1.5px solid rgba(239,231,212,.1);color:var(--cream);text-decoration:none;transition:all .22s;" onmouseover="this.style.background='rgba(239,231,212,.09)'" onmouseout="this.style.background='rgba(239,231,212,.04)'">
            <div style="font-size:1.3rem;width:36px;height:36px;background:rgba(184,135,42,.1);border-radius:8px;display:flex;align-items:center;justify-content:center;flex-shrink:0;">🌿</div>
            <div><div style="font-size:.83rem;font-weight:500;">Tìm dịch vụ phù hợp với mình</div><div style="font-size:.72rem;color:rgba(239,231,212,.4);margin-top:2px;">Lộ trình · Trị liệu · Dưỡng sinh</div></div>
          </a>
          <a href="{bl_href}" style="display:flex;align-items:center;gap:14px;padding:14px 16px;border-radius:10px;background:rgba(239,231,212,.04);border:1.5px solid rgba(239,231,212,.1);color:var(--cream);text-decoration:none;transition:all .22s;" onmouseover="this.style.background='rgba(239,231,212,.09)'" onmouseout="this.style.background='rgba(239,231,212,.04)'">
            <div style="font-size:1.3rem;width:36px;height:36px;background:rgba(184,135,42,.1);border-radius:8px;display:flex;align-items:center;justify-content:center;flex-shrink:0;">🔬</div>
            <div><div style="font-size:.83rem;font-weight:500;">Hiểu bệnh / triệu chứng của mình</div><div style="font-size:.72rem;color:rgba(239,231,212,.4);margin-top:2px;">Trung tâm Hiểu bệnh · YHCT + YHHĐ</div></div>
          </a>
          <a href="{ht_href}" style="display:flex;align-items:center;gap:14px;padding:14px 16px;border-radius:10px;background:rgba(239,231,212,.04);border:1.5px solid rgba(239,231,212,.1);color:var(--cream);text-decoration:none;transition:all .22s;" onmouseover="this.style.background='rgba(239,231,212,.09)'" onmouseout="this.style.background='rgba(239,231,212,.04)'">
            <div style="font-size:1.3rem;width:36px;height:36px;background:rgba(184,135,42,.1);border-radius:8px;display:flex;align-items:center;justify-content:center;flex-shrink:0;">🧭</div>
            <div><div style="font-size:.83rem;font-weight:500;">Chưa biết bắt đầu từ đâu</div><div style="font-size:.72rem;color:rgba(239,231,212,.4);margin-top:2px;">Quiz · Cẩm nang · Không áp lực</div></div>
          </a>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ═══ B02: 4 ĐIỂM KHÁC BIỆT ═══ -->
<section class="section section--white" aria-labelledby="b02-h2">
  <div class="wrap">
    <div class="section-header section-header--center">
      <div class="eyebrow sr">Khác biệt ở đâu</div>
      <h2 class="section-title sr d1" id="b02-h2">Không phải câu slogan. Là cách làm việc thật.</h2>
      <p class="section-sub sr d2" style="margin:14px auto 0;">Bốn điểm này là nguyên tắc vận hành — giữ từ đầu và sẽ giữ mãi.</p>
    </div>
    <div class="hub-grid hub-grid--4 sr d1">
      <div class="card">
        <div style="font-family:var(--f-serif);font-size:2.5rem;font-weight:300;color:var(--cream-2);margin-bottom:var(--s3);">I</div>
        <div class="card-title">Biện chứng trước khi kê đơn</div>
        <p class="card-desc">Không dùng cùng một cách cho những người có biểu hiện giống nhau. Thể bệnh khác nhau — phác đồ phải khác nhau.</p>
        <a href="{rel_path(from_file,'about_phuong_phap')}" class="card-link">Phương pháp tiếp cận {ARROW}</a>
      </div>
      <div class="card">
        <div style="font-family:var(--f-serif);font-size:2.5rem;font-weight:300;color:var(--cream-2);margin-bottom:var(--s3);">II</div>
        <div class="card-title">Giải thích cơ chế là dịch vụ</div>
        <p class="card-desc">Không chỉ khám. Người bệnh hiểu cơ thể mình đang lệch ở đâu — vì người hiểu bệnh mới tự giữ được kết quả.</p>
        <a href="{rel_path(from_file,'about_triet_ly')}" class="card-link">Triết lý thương hiệu {ARROW}</a>
      </div>
      <div class="card">
        <div style="font-family:var(--f-serif);font-size:2.5rem;font-weight:300;color:var(--cream-2);margin-bottom:var(--s3);">III</div>
        <div class="card-title">Dưỡng sinh 4 trụ cột là nền</div>
        <p class="card-desc">Ăn · Ngủ · Vận động · Cảm xúc cá nhân hóa theo thể trạng. Không có nền bền, thuốc không giữ được lâu.</p>
        <a href="{ds_href}" class="card-link">Dưỡng sinh cá nhân hóa {ARROW}</a>
      </div>
      <div class="card">
        <div style="font-family:var(--f-serif);font-size:2.5rem;font-weight:300;color:var(--cream-2);margin-bottom:var(--s3);">IV</div>
        <div class="card-title">Đồng hành sau khám là nghĩa vụ</div>
        <p class="card-desc">Không phải dịch vụ bổ sung. Không bệnh nhân nào bị bỏ lại — CSKH theo dõi theo mốc đã hẹn.</p>
        <a href="{qr_href}" class="card-link">Quy trình &amp; đồng hành {ARROW}</a>
      </div>
    </div>
  </div>
</section>

<!-- ═══ B03: 4 CỬA VÀO ═══ -->
<section class="section section--pale" aria-labelledby="b03-h2" id="b03">
  <div class="wrap">
    <div class="section-header section-header--center">
      <div class="eyebrow sr">Bản đồ toàn site</div>
      <h2 class="section-title sr d1" id="b03-h2">Bạn muốn đi vào từ đâu?</h2>
      <p class="section-sub sr d2" style="margin:14px auto 0;">Chọn điều gần nhất với bạn lúc này — mỗi lối vào sẽ dẫn bạn đến đúng nơi cần.</p>
    </div>
    <div class="hub-grid hub-grid--4 sr d1">
      <a href="{about_href}" class="card" style="text-decoration:none;color:inherit;cursor:pointer;border:2px solid var(--cream-2);transition:all .28s;">
        <div style="font-family:var(--f-serif);font-size:1.4rem;font-weight:300;color:var(--cream-3);margin-bottom:var(--s4);">01</div>
        <div class="card-title">Tôi muốn hiểu Tâm Đạo là nơi gì</div>
        <p class="card-desc">Triết lý · Thu Phong · Phương pháp · Quy trình khám</p>
        <div class="card-link">Tìm hiểu {ARROW}</div>
      </a>
      <a href="{dv_href}" class="card" style="text-decoration:none;color:inherit;cursor:pointer;border:2px solid var(--cream-2);transition:all .28s;">
        <div style="font-family:var(--f-serif);font-size:1.4rem;font-weight:300;color:var(--cream-3);margin-bottom:var(--s4);">02</div>
        <div class="card-title">Tôi muốn tìm dịch vụ phù hợp</div>
        <p class="card-desc">Lộ trình điều trị · Trị liệu · Dưỡng sinh · Theo vấn đề</p>
        <div class="card-link">Xem dịch vụ {ARROW}</div>
      </a>
      <a href="{bl_href}" class="card" style="text-decoration:none;color:inherit;cursor:pointer;border:2px solid var(--cream-2);transition:all .28s;">
        <div style="font-family:var(--f-serif);font-size:1.4rem;font-weight:300;color:var(--cream-3);margin-bottom:var(--s4);">03</div>
        <div class="card-title">Tôi muốn hiểu bệnh mình đang gặp</div>
        <p class="card-desc">YHHĐ + YHCT + phục hồi · Không phải để bán dịch vụ</p>
        <div class="card-link">Hiểu bệnh {ARROW}</div>
      </a>
      <a href="{ht_href}" class="card" style="text-decoration:none;color:inherit;cursor:pointer;border:2px solid var(--cream-2);transition:all .28s;">
        <div style="font-family:var(--f-serif);font-size:1.4rem;font-weight:300;color:var(--cream-3);margin-bottom:var(--s4);">04</div>
        <div class="card-title">Tôi chưa biết bắt đầu từ đâu</div>
        <p class="card-desc">Quiz tự soi · Cẩm nang miễn phí · Định hướng không áp lực</p>
        <div class="card-link">Tìm điểm bắt đầu {ARROW}</div>
      </a>
    </div>
  </div>
</section>

<!-- ═══ B04: BẮT ĐẦU TỪ ĐÂU ═══ -->
<section class="section section--cream" id="b04">
  <div class="wrap">
    <div style="display:grid;grid-template-columns:320px 1fr;gap:var(--s8);align-items:center;">
      <div>
        <div class="eyebrow sr">Không áp lực</div>
        <h2 style="font-family:var(--f-serif);font-size:clamp(1.4rem,2.5vw,2rem);font-weight:400;color:var(--ink);margin:var(--s2) 0 var(--s3);" class="sr d1">Bắt đầu từ tình huống của bạn</h2>
        <p style="font-size:.88rem;color:var(--ink-3);line-height:1.7;margin-bottom:var(--s4);" class="sr d2">Bạn không cần biết mình bị gì trước khi bắt đầu. Chọn tình huống gần nhất — chúng tôi dẫn bạn đi tiếp.</p>
        <a href="{quiz_href}" style="display:flex;align-items:center;gap:14px;padding:16px 20px;background:linear-gradient(135deg,var(--ink),var(--ink-2));border-radius:12px;color:var(--cream);text-decoration:none;transition:transform .22s;" class="sr d3" onmouseover="this.style.transform='translateY(-2px)'" onmouseout="this.style.transform='none'">
          <div style="width:44px;height:44px;border-radius:8px;background:rgba(184,135,42,.15);display:flex;align-items:center;justify-content:center;font-size:1.3rem;flex-shrink:0;">🎯</div>
          <div>
            <div style="font-size:.63rem;color:rgba(239,231,212,.5);letter-spacing:.08em;text-transform:uppercase;margin-bottom:2px;">Bước vào nhỏ nhất</div>
            <div style="font-size:.9rem;font-weight:600;">Làm quiz tự soi thể trạng</div>
            <div style="font-size:.7rem;color:rgba(239,231,212,.4);margin-top:2px;">Miễn phí · 12 câu · 5 phút · Không cần email</div>
          </div>
        </a>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;" class="sr d1">
        <a href="{rel_path(from_file,'ht_chua_biet')}" class="card" style="text-decoration:none;color:inherit;display:flex;gap:14px;align-items:flex-start;padding:18px 20px;">
          <div style="font-size:1.3rem;flex-shrink:0;padding-top:2px;">🌱</div>
          <div><div style="font-size:.85rem;font-weight:500;color:var(--ink);margin-bottom:3px;">Tôi chưa biết mình gặp gì</div><div style="font-size:.76rem;color:var(--ink-4);">Cơ thể không ổn nhưng chưa gọi tên được</div></div>
        </a>
        <a href="{rel_path(from_file,'ht_trieu_chung_ro')}" class="card" style="text-decoration:none;color:inherit;display:flex;gap:14px;align-items:flex-start;padding:18px 20px;">
          <div style="font-size:1.3rem;flex-shrink:0;padding-top:2px;">🔍</div>
          <div><div style="font-size:.85rem;font-weight:500;color:var(--ink);margin-bottom:3px;">Tôi đã có triệu chứng rõ</div><div style="font-size:.76rem;color:var(--ink-4);">Muốn hiểu cơ chế và bước đúng</div></div>
        </a>
        <a href="{rel_path(from_file,'ht_tu_cham')}" class="card" style="text-decoration:none;color:inherit;display:flex;gap:14px;align-items:flex-start;padding:18px 20px;">
          <div style="font-size:1.3rem;flex-shrink:0;padding-top:2px;">🌿</div>
          <div><div style="font-size:.85rem;font-weight:500;color:var(--ink);margin-bottom:3px;">Tôi muốn tự chăm trước</div><div style="font-size:.76rem;color:var(--ink-4);">Cẩm nang và checklist tự áp dụng</div></div>
        </a>
        <a href="{rel_path(from_file,'ht_o_xa')}" class="card" style="text-decoration:none;color:inherit;display:flex;gap:14px;align-items:flex-start;padding:18px 20px;">
          <div style="font-size:1.3rem;flex-shrink:0;padding-top:2px;">📍</div>
          <div><div style="font-size:.85rem;font-weight:500;color:var(--ink);margin-bottom:3px;">Tôi ở xa Hà Nội</div><div style="font-size:.76rem;color:var(--ink-4);">Hỗ trợ từ xa — điều kiện và quy trình</div></div>
        </a>
        <a href="{rel_path(from_file,'ht_hoi_thay')}" class="card" style="text-decoration:none;color:inherit;display:flex;gap:14px;align-items:flex-start;padding:18px 20px;grid-column:span 2;">
          <div style="font-size:1.3rem;flex-shrink:0;padding-top:2px;">👨‍👩‍👧</div>
          <div><div style="font-size:.85rem;font-weight:500;color:var(--ink);margin-bottom:3px;">Tôi đang hỏi thay người thân</div><div style="font-size:.76rem;color:var(--ink-4);">Chuẩn bị đúng trước khi đưa người thân đến</div></div>
        </a>
      </div>
    </div>
  </div>
</section>

<!-- ═══ B05: DỊCH VỤ ═══ -->
<section class="section section--white" aria-labelledby="b05-h2">
  <div class="wrap">
    <div class="section-header">
      <div class="eyebrow sr">Dịch vụ</div>
      <h2 class="section-title sr d1" id="b05-h2">Không phải ai bệnh giống nhau<br>cũng cần chữa <em>giống nhau</em></h2>
      <p class="section-sub sr d2">Dịch vụ được thiết kế để đi cùng người bệnh từ bước đầu tiên đến khi phục hồi thật sự từ gốc.</p>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s4);margin-top:var(--s5);" class="sr d1">
      <a href="{rel_path(from_file,'dv_lo_trinh')}" class="card" style="text-decoration:none;color:inherit;display:flex;gap:20px;">
        <div class="card-icon card-icon--red">{SVG('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>')}</div>
        <div><div class="card-title">Khám &amp; Lộ trình điều trị</div><p class="card-desc">Biện chứng luận trị · Phác đồ cá nhân · Theo dõi định kỳ</p><div class="card-link">Xem lộ trình {ARROW}</div></div>
      </a>
      <a href="{tl_href}" class="card" style="text-decoration:none;color:inherit;display:flex;gap:20px;">
        <div class="card-icon" style="background:var(--gold-pale);color:var(--gold);">{SVG('<path d="M14.5 10c-.83 0-1.5-.67-1.5-1.5v-5c0-.83.67-1.5 1.5-1.5s1.5.67 1.5 1.5v5c0 .83-.67 1.5-1.5 1.5z"/><rect x="9" y="10" width="6" height="4"/>')}</div>
        <div><div class="card-title">Trị liệu không dùng thuốc</div><p class="card-desc">Châm cứu · Điện châm · Xoa bóp · Dưỡng khí</p><div class="card-link">Xem trị liệu {ARROW}</div></div>
      </a>
      <a href="{ds_href}" class="card" style="text-decoration:none;color:inherit;display:flex;gap:20px;">
        <div class="card-icon" style="background:var(--sage-lt);color:var(--sage);">{SVG('<path d="M12 2a10 10 0 1 0 10 10 10 10 0 0 0-10-10zm0 4a2 2 0 1 1-2 2 2 2 0 0 1 2-2zm4 10H8a4 4 0 0 1 8 0z"/>')}</div>
        <div><div class="card-title">Dưỡng sinh cá nhân hóa</div><p class="card-desc">4 trụ cột Ăn–Ngủ–Vận động–Cảm xúc theo thể trạng</p><div class="card-link">Xem dưỡng sinh {ARROW}</div></div>
      </a>
      <a href="{tvd_href}" class="card" style="text-decoration:none;color:inherit;display:flex;gap:20px;">
        <div class="card-icon" style="background:var(--cream-2);color:var(--ink-2);">{SVG('<circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/>')}</div>
        <div><div class="card-title">Tìm theo vấn đề sức khỏe</div><p class="card-desc">Bắt đầu từ vấn đề bạn đang gặp — không cần biết tên dịch vụ</p><div class="card-link">Tìm theo vấn đề {ARROW}</div></div>
      </a>
    </div>
  </div>
</section>

<!-- ═══ B06: TÌM THEO VẤN ĐỀ ═══ -->
<section class="section section--ink" aria-labelledby="b06-h2">
  <div class="wrap">
    <div style="display:grid;grid-template-columns:360px 1fr;gap:var(--s8);align-items:center;">
      <div>
        <div class="eyebrow sr" style="color:rgba(184,135,42,.65);">Vấn đề của bạn</div>
        <h2 style="font-family:var(--f-serif);font-size:clamp(1.5rem,2.5vw,2.2rem);font-weight:400;color:var(--cream);margin:var(--s2) 0 var(--s3);" class="sr d1" id="b06-h2">Bắt đầu từ những gì<br><em style="color:var(--gold-lt);">bạn đang gặp</em></h2>
        <p style="font-size:.88rem;color:rgba(239,231,212,.55);line-height:1.7;" class="sr d2">Chọn vấn đề gần nhất — chúng tôi chỉ bạn đến cả góc nhìn bệnh lý lẫn hướng hỗ trợ phù hợp.</p>
      </div>
      <div class="sr d1">
        <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:var(--s4);">
          {"".join(f'<a href="{h}" style="display:flex;align-items:center;gap:10px;padding:14px 20px;border-radius:40px;background:rgba(239,231,212,.07);border:1.5px solid rgba(239,231,212,.14);font-size:.84rem;color:rgba(239,231,212,.75);font-weight:500;text-decoration:none;transition:all .22s;" onmouseover="this.style.background=\'rgba(239,231,212,.13)\';this.style.borderColor=\'rgba(184,135,42,.35)\';this.style.color=\'var(--cream)\'" onmouseout="this.style.background=\'rgba(239,231,212,.07)\';this.style.borderColor=\'rgba(239,231,212,.14)\';this.style.color=\'rgba(239,231,212,.75)\'">{icon} {label}</a>' for h,icon,label in [
            (mn_href,'🌙','Mất ngủ · khó ngủ'),
            (met_href,'⚡','Mệt mỏi · khí huyết kém'),
            (th_href,'🍃','Tiêu hóa kém · đầy bụng'),
            (st_href,'🌊','Căng thẳng · lo âu'),
            (pn_href,'💗','Phụ nữ trung niên kiệt sức'),
            (dn_href,'🦴','Đau nhức cơ xương khớp'),
          ])}
        </div>
        <div style="margin-top:var(--s4);display:flex;align-items:center;gap:10px;font-size:.82rem;color:rgba(239,231,212,.4);">
          Chưa rõ vấn đề là gì? <a href="{bl_tc_href}" style="color:rgba(184,135,42,.7);text-decoration:underline;text-underline-offset:3px;">Tôi chỉ biết triệu chứng →</a>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ═══ B07: TRUNG TÂM HIỂU BỆNH ═══ -->
<section class="section section--pale" aria-labelledby="b07-h2">
  <div class="wrap">
    <div style="display:grid;grid-template-columns:1fr 2fr;gap:var(--s8);align-items:center;">
      <div>
        <div class="eyebrow sr">Trung tâm Hiểu bệnh</div>
        <h2 style="font-family:var(--f-serif);font-size:clamp(1.5rem,2.5vw,2.1rem);font-weight:400;color:var(--ink);margin:var(--s2) 0 var(--s3);" class="sr d1" id="b07-h2">Hiểu bệnh đúng hơn — dưới nhiều lăng kính</h2>
        <p style="font-size:.88rem;color:var(--ink-3);line-height:1.7;margin-bottom:var(--s4);" class="sr d2">Y học hiện đại nói gì. YHCT nhìn gì. Không phải để bán dịch vụ — mà để anh/chị hiểu đúng hơn trước khi hành động.</p>
        <a href="{bl_href}" class="btn btn-outline" style="font-size:.8rem;">Vào Trung tâm Hiểu bệnh</a>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;" class="sr d1">
        {"".join(f'<a href="{h}" class="card" style="text-decoration:none;color:inherit;padding:22px 20px;"><div style="font-size:1.4rem;margin-bottom:10px;">{icon}</div><div class="card-title" style="font-size:.98rem;">{title}</div><p class="card-desc" style="font-size:.75rem;">{desc}</p></a>' for h,icon,title,desc in [
          (bl_href,'🔬','Theo bệnh / vấn đề','6 disease hubs với góc nhìn YHHĐ và YHCT song song'),
          (bl_tc_href,'🩺','Theo triệu chứng','Chưa biết tên bệnh — bắt đầu từ biểu hiện'),
          (rel_path(from_file,'bl_hanh_trinh'),'🗺️','Theo hành trình bệnh','Bạn đang ở giai đoạn nào — trước, đang, sau điều trị'),
          (rel_path(from_file,'bl_bat_dau'),'🧭','Tôi nên bắt đầu từ đâu?','Phân luồng 4 tình huống — tìm đúng bước tiếp'),
        ])}
        <div style="grid-column:span 2;margin-top:4px;"><div class="disclaimer">⚠️ Nội dung mang tính tham khảo — không thay thế thăm khám.</div></div>
      </div>
    </div>
  </div>
</section>

<!-- ═══ B08: CẨM NANG ═══ -->
<section class="section section--cream" aria-labelledby="b08-h2">
  <div class="wrap">
    <div class="section-header section-header--center">
      <div class="eyebrow sr">Cẩm nang YHCT &amp; Dưỡng sinh</div>
      <h2 class="section-title sr d1" id="b08-h2">Hiểu cơ thể — trước khi cần điều trị</h2>
      <p class="section-sub sr d2" style="margin:14px auto 0;">Từ cơ chế tạng phủ đến dưỡng sinh theo mùa — thư viện tri thức để sống đúng hơn với cơ thể mình.</p>
    </div>
    <div class="hub-grid sr d1">
      {b08_cards(from_file)}
    </div>
  </div>
</section>

<!-- ═══ B09: TÀI NGUYÊN MIỄN PHÍ ═══ -->
<section class="section section--white" aria-labelledby="b09-h2">
  <div class="wrap">
    <div class="section-header">
      <div class="eyebrow sr">Tầng A — Bước vào nhỏ nhất</div>
      <h2 class="section-title sr d1" id="b09-h2">Bắt đầu bằng một bước nhỏ — nhưng <em>đúng</em></h2>
      <p class="section-sub sr d2">Không cần đăng ký. Không cần quyết định gì vội. Dùng ngay.</p>
    </div>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:var(--s3);margin-top:var(--s5);" class="sr d1">
      {"".join(f'<a href="{h}" class="card" style="text-decoration:none;color:inherit;display:flex;flex-direction:column;"><div style="font-size:.63rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;margin-bottom:12px;color:{tc};">{tag}</div><div class="card-title">{title}</div><p class="card-desc">{desc}</p><div class="card-link" style="margin-top:auto;padding-top:var(--s3);">{cta} {ARROW}</div></a>' for h,tag,tc,title,desc,cta in [
        (quiz_href,'Quiz · 5 phút · Miễn phí','var(--gold)','Quiz tự soi thể trạng','12 câu · ngôn ngữ đời thường · gợi ý hướng đọc. Không email.','Làm quiz miễn phí'),
        (cn_tv_href,'PDF · Miễn phí','var(--red-mid)','Cẩm nang theo vấn đề','6 cẩm nang PDF cho 6 vấn đề phổ biến nhất — tải về ngay.','Tải về'),
        (ck_href,'Checklist · 7 ngày','var(--sage)','Checklist thực hành','4 thực hành nhỏ mỗi ngày · in ra và tick từng ô.','Xem checklist'),
        (cn_mua_href,'Theo mùa · Cập nhật quý','var(--gold)','Cẩm nang theo mùa','Xuân/Hạ/Thu/Đông — dưỡng sinh đúng nhịp thiên nhiên.','Xem mùa này'),
        (ws_href,'Livestream · Cộng đồng','var(--sage)','Workshop &amp; Wellness','Lịch chia sẻ và tài liệu từ Thu Phong. Cộng đồng nhỏ.','Xem lịch'),
        (tv_href,'Tất cả tài nguyên','var(--ink-3)','Xem toàn bộ tài nguyên','Quiz · Cẩm nang · Checklist · Workshop · Wellness Circle.','Khám phá'),
      ])}
    </div>
  </div>
</section>

<!-- ═══ B10: THU PHONG ═══ -->
<section class="section section--ink" aria-labelledby="b10-h2">
  <div class="wrap">
    <div style="display:grid;grid-template-columns:400px 1fr;gap:var(--s9);align-items:center;position:relative;">
      <div style="aspect-ratio:4/5;border-radius:var(--r-xl);background:linear-gradient(135deg,rgba(239,231,212,.08),rgba(184,135,42,.06));border:1px solid rgba(239,231,212,.1);display:flex;align-items:center;justify-content:center;" class="sr d1">
        <div style="text-align:center;font-family:var(--f-serif);font-size:5rem;color:rgba(184,135,42,.15);">T<br><small style="font-size:1rem;color:rgba(239,231,212,.2);letter-spacing:.1em;">[Ảnh thật Thu Phong]</small></div>
      </div>
      <div class="sr d2">
        <div class="eyebrow" style="color:rgba(184,135,42,.65);">Thu Phong · Chuyên gia YHCT</div>
        <blockquote class="pull pull--ink" style="margin:var(--s3) 0 var(--s5);" id="b10-h2">
          "Làm chậm hơn thị trường.<br>Vì chữa đúng không thể đi vội."
        </blockquote>
        <p style="font-size:.9rem;color:rgba(239,231,212,.58);line-height:1.75;margin-bottom:var(--s5);">Thu Phong không đứng sau thương hiệu — Thu Phong là người giữ chuẩn chuyên môn, giữ tinh thần và giữ ranh giới của Tâm Đạo. Không hứa điều không chắc. Không dùng nỗi sợ để bán. Làm nghề như thế từ đầu.</p>
        <div style="display:flex;gap:10px;flex-wrap:wrap;">
          <a href="{tp_href}" class="btn btn-secondary">Tìm hiểu Thu Phong</a>
          <a href="{rel_path(from_file,'about_triet_ly')}" class="btn btn-ink-inv">Triết lý thương hiệu</a>
        </div>
        <div style="margin-top:var(--s5);padding-top:var(--s4);border-top:1px solid rgba(239,231,212,.1);display:flex;flex-wrap:wrap;gap:14px;">
          {"".join(f'<div style="display:flex;align-items:center;gap:7px;font-size:.74rem;color:rgba(239,231,212,.38);"><span style="font-size:.45rem;color:rgba(184,135,42,.4);">◆</span>{t}</div>' for t in ['Y học cổ truyền','Dưỡng sinh','Dinh dưỡng lâm sàng','Tứ chẩn · Biện chứng','Châm cứu · Xoa bóp'])}
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ═══ B11: QUY TRÌNH ═══ -->
<section class="section section--pale" aria-labelledby="b11-h2">
  <div class="wrap">
    <div class="section-header section-header--center">
      <div class="eyebrow sr">Không bất ngờ</div>
      <h2 class="section-title sr d1" id="b11-h2">Từ liên hệ đến đồng hành — <em>quy trình rõ ràng 5 bước</em></h2>
      <p class="section-sub sr d2" style="margin:14px auto 0;">Minh bạch từ bước đầu. Không có gì bất ngờ về quy trình.</p>
    </div>
    <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:0;margin:var(--s7) 0 var(--s6);position:relative;" class="sr d1">
      <div style="position:absolute;top:28px;left:10%;right:10%;height:1.5px;background:linear-gradient(90deg,var(--cream-3),var(--cream-2),var(--cream-3));z-index:0;"></div>
      {"".join(f'<div style="display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 12px;position:relative;z-index:1;"><div style="width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:{"var(--red)" if i==1 else "var(--white)"};border:2px solid {"var(--red)" if i==1 else "var(--cream-2)"};font-family:var(--f-serif);font-size:1.15rem;font-weight:400;color:{"var(--white)" if i==1 else "var(--ink-3)"};margin-bottom:16px;">{i}</div><div style="font-size:.83rem;font-weight:600;color:var(--ink);margin-bottom:6px;">{title}</div><p style="font-size:.74rem;color:var(--ink-4);line-height:1.6;">{desc}</p></div>' for i,title,desc in [
        (1,'Liên hệ · Trao đổi','Nhắn Zalo mô tả ngắn — định hướng sơ bộ không áp lực'),
        (2,'Buổi khám đầy đủ','45–60 phút · Tứ chẩn đầy đủ · Không vội không ép'),
        (3,'Giải thích cơ chế','Bạn hiểu cơ thể đang lệch ở đâu — không chỉ nhận đơn'),
        (4,'Lộ trình theo dõi','Phác đồ riêng · Dưỡng sinh riêng · Theo dõi theo mốc'),
        (5,'Duy trì đồng hành','CSKH follow-up · Không bị bỏ lại sau điều trị'),
      ])}
    </div>
    <div style="display:flex;gap:12px;justify-content:center;" class="sr d2">
      <a href="{qr_href}" class="btn btn-outline">Xem quy trình khám</a>
      <a href="{rel_path(from_file,'lh_truoc_khi_den')}" class="btn btn-ghost">Trước khi đến khám</a>
      <a href="{lh_href}" class="btn btn-secondary">Liên hệ &amp; Đặt lịch</a>
    </div>
  </div>
</section>

<!-- ═══ B12: CƠ SỞ ═══ -->
<section class="section section--cream" aria-labelledby="b12-h2">
  <div class="wrap">
    <div class="section-header section-header--center">
      <div class="eyebrow sr">Địa điểm</div>
      <h2 class="section-title sr d1" id="b12-h2">2 cơ sở tại Hà Nội và hỗ trợ từ xa</h2>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:var(--s4);margin-top:var(--s6);" class="sr d1">
      <div class="card">
        <div style="font-size:.62rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--gold);margin-bottom:14px;">Cơ sở 1</div>
        <div class="card-title">Trần Quốc Hoàn, Cầu Giấy</div>
        <div style="display:flex;flex-direction:column;gap:8px;margin-top:12px;">
          <div style="font-size:.8rem;color:var(--ink-3);">📍 Cầu Giấy, Hà Nội</div>
          <div style="font-size:.8rem;color:var(--ink-3);">📞 {BRAND['phone']}</div>
          <div style="background:var(--cream);border-radius:8px;padding:10px 12px;margin-top:8px;">
            <div style="display:flex;justify-content:space-between;font-size:.75rem;color:var(--ink-3);margin-bottom:3px;"><span>T2–T6</span><span>8:00–18:00</span></div>
            <div style="display:flex;justify-content:space-between;font-size:.75rem;color:var(--ink-3);"><span>T7</span><span>8:00–12:00</span></div>
          </div>
        </div>
        <a href="{co_so_href}" class="btn btn-ghost" style="margin-top:var(--s4);font-size:.78rem;">Xem đường đi →</a>
      </div>
      <div class="card">
        <div style="font-size:.62rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--sage);margin-bottom:14px;">Cơ sở 2</div>
        <div class="card-title">Vinhomes Gardenia, Cầu Diễn</div>
        <div style="display:flex;flex-direction:column;gap:8px;margin-top:12px;">
          <div style="font-size:.8rem;color:var(--ink-3);">📍 Nam Từ Liêm / Cầu Diễn</div>
          <div style="font-size:.8rem;color:var(--ink-3);">📞 {BRAND['phone']}</div>
          <div style="background:var(--cream);border-radius:8px;padding:10px 12px;margin-top:8px;">
            <div style="display:flex;justify-content:space-between;font-size:.75rem;color:var(--ink-3);margin-bottom:3px;"><span>T2–T6</span><span>8:00–17:00</span></div>
            <div style="display:flex;justify-content:space-between;font-size:.75rem;color:var(--ink-3);"><span>T7</span><span>8:00–12:00</span></div>
          </div>
        </div>
        <a href="{co_so_href}" class="btn btn-ghost" style="margin-top:var(--s4);font-size:.78rem;">Xem đường đi →</a>
      </div>
      <div class="card" style="background:var(--ink);border-color:transparent;">
        <div style="font-size:.62rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:rgba(184,135,42,.7);margin-bottom:14px;">Không đến được</div>
        <div class="card-title" style="color:var(--cream);">Hỗ trợ từ xa</div>
        <div style="display:flex;flex-direction:column;gap:8px;margin-top:12px;">
          <div style="font-size:.8rem;color:rgba(239,231,212,.55);">💬 Phân tích thể bệnh qua Zalo</div>
          <div style="font-size:.8rem;color:rgba(239,231,212,.55);">📋 Phác đồ và dưỡng sinh từ xa</div>
          <div style="font-size:.73rem;color:rgba(239,231,212,.35);margin-top:4px;">Cần thỏa điều kiện — xem trang hỗ trợ từ xa</div>
        </div>
        <a href="{lh_oxa_href}" class="btn btn-ink-inv" style="margin-top:var(--s4);font-size:.78rem;">Xem hỗ trợ từ xa →</a>
      </div>
    </div>
    <div style="text-align:center;margin-top:var(--s5);" class="sr">
      <a href="{BRAND['zalo']}" class="btn btn-secondary" target="_blank" rel="noopener">💬 Trao đổi trước qua Zalo — {BRAND['phone']}</a>
    </div>
  </div>
</section>"""
