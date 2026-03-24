#!/usr/bin/env python3
"""
TÂM ĐẠO Y QUÁN — STATIC SITE BUILDER
=====================================
Chạy lệnh này để build toàn bộ 105+ trang HTML tĩnh:

    python3 build_site.py

Kết quả: thư mục /dist/ chứa toàn bộ site sẵn sàng deploy.

YÊU CẦU:
  - Python 3.8+
  - Không cần thư viện nào ngoài stdlib
  - Đặt logo vào: /assets/img/logo.png (hoặc dùng logo_b64.txt)

CẤU TRÚC OUTPUT:
  dist/
    index.html
    assets/
      css/global.css
      js/site.js
      img/logo.png
    ve-tam-dao/
      index.html
      thu-phong.html
      ...
    dich-vu/
      index.html
      lo-trinh-dieu-tri.html
      ...
    benh-ly/ ...
    cam-nang/ ...
    bat-dau-tu-dau/ ...
    lien-he-dat-lich/ ...
    tai-nguyen-mien-phi/ ...
"""

import os
import sys
import json
import shutil
from pathlib import Path
from datetime import datetime

# Import config
sys.path.insert(0, str(Path(__file__).parent))
from site_config import PAGES, HEADER_NAV, HEADER_CTA_SECONDARY, HEADER_CTA_PRIMARY, FOOTER_COLS, BRAND, CROSS_LINKS

# ════════════════════════════════════════════════════════════
# PATHS
# ════════════════════════════════════════════════════════════
BUILD_DIR   = Path(__file__).parent
DIST_DIR    = BUILD_DIR / "dist"
ASSETS_DIR  = DIST_DIR / "assets"
LOGO_B64_FILE = BUILD_DIR / "logo_b64.txt"

# ════════════════════════════════════════════════════════════
# HELPERS — URL resolution
# ════════════════════════════════════════════════════════════
def url_of(key: str) -> str:
    """Lấy URL production của một page key."""
    return PAGES[key]["url"]

def file_of(key: str) -> str:
    """Lấy relative file path của một page key."""
    return PAGES[key]["file"]

def title_of(key: str) -> str:
    return PAGES[key]["title"].split(" | ")[0]

def rel_path(from_file: str, to_key: str) -> str:
    """
    Tính relative path từ một file đến một trang khác.
    Ví dụ: từ cam-nang/duong-sinh/an-uong.html đến ve-tam-dao/thu-phong.html
    → ../../ve-tam-dao/thu-phong.html
    """
    from_parts = Path(from_file).parent.parts
    to_file    = file_of(to_key)
    from_path  = Path("/" + "/".join(from_parts))
    to_path    = Path("/" + to_file)
    try:
        rel = os.path.relpath(str(to_path), str(from_path))
    except ValueError:
        rel = to_file
    return rel

def asset_path(from_file: str, asset: str) -> str:
    """Path đến file trong /assets/ từ vị trí của from_file."""
    depth = len(Path(from_file).parts) - 1
    prefix = "../" * depth if depth > 0 else "./"
    return prefix + "assets/" + asset

# ════════════════════════════════════════════════════════════
# LOGO
# ════════════════════════════════════════════════════════════
def get_logo_src(from_file: str) -> str:
    """Trả về src cho logo tag — base64 hoặc path."""
    if LOGO_B64_FILE.exists():
        b64 = LOGO_B64_FILE.read_text().strip()
        return f"data:image/png;base64,{b64}"
    return asset_path(from_file, "img/logo.png")

# ════════════════════════════════════════════════════════════
# HEAD
# ════════════════════════════════════════════════════════════
def build_head(page_key: str, from_file: str) -> str:
    p      = PAGES[page_key]
    css    = asset_path(from_file, "css/global.css")
    canon  = BRAND["domain"] + p["url"]
    schema = p.get("schema", ["WebPage"])
    og_type = "article" if "Article" in schema else "website"
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{p['title']} | Tâm Đạo Y Quán</title>
<meta name="description" content="{p['meta']}">
<link rel="canonical" href="{canon}">
<meta property="og:title"       content="{p['title']}">
<meta property="og:description" content="{p['meta']}">
<meta property="og:type"        content="{og_type}">
<meta property="og:url"         content="{canon}">
<meta property="og:site_name"   content="Tâm Đạo Y Quán">
<meta name="twitter:card"        content="summary_large_image">
<meta name="twitter:title"       content="{p['title']}">
<meta name="twitter:description" content="{p['meta']}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&family=Be+Vietnam+Pro:wght@300;400;500;600&display=swap">
<link rel="stylesheet" href="{css}">
</head>
<body>"""

# ════════════════════════════════════════════════════════════
# STRUCTURED DATA / JSON-LD
# ════════════════════════════════════════════════════════════
def build_jsonld(page_key: str) -> str:
    p      = PAGES[page_key]
    schema = p.get("schema", ["WebPage"])[0]
    url    = BRAND["domain"] + p["url"]

    if schema == "Organization" or schema == "MedicalOrganization":
        data = {
            "@context": "https://schema.org",
            "@type": "MedicalOrganization",
            "name": BRAND["name"],
            "url": BRAND["domain"],
            "telephone": BRAND["phone"],
            "address": [
                {"@type": "PostalAddress", "streetAddress": BRAND["address_1"], "addressLocality": "Hà Nội", "addressCountry": "VN"},
                {"@type": "PostalAddress", "streetAddress": BRAND["address_2"], "addressLocality": "Hà Nội", "addressCountry": "VN"},
            ],
            "description": BRAND["tagline"],
        }
    elif schema == "Article":
        data = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": p["title"],
            "description": p["meta"],
            "url": url,
            "author": {"@type": "Person", "name": "Thu Phong", "url": BRAND["domain"] + "/ve-tam-dao-y-quan/thu-phong"},
            "publisher": {"@type": "Organization", "name": BRAND["name"], "url": BRAND["domain"]},
            "dateModified": datetime.now().strftime("%Y-%m-%d"),
        }
    elif schema == "FAQPage":
        data = {"@context": "https://schema.org", "@type": "FAQPage", "url": url}
    elif schema == "Person":
        data = {
            "@context": "https://schema.org",
            "@type": "Person",
            "name": "Thu Phong",
            "jobTitle": "Chuyên gia Y học cổ truyền",
            "worksFor": {"@type": "Organization", "name": BRAND["name"]},
            "url": url,
        }
    elif schema == "LocalBusiness":
        data = {
            "@context": "https://schema.org",
            "@type": "MedicalClinic",
            "name": BRAND["name"],
            "telephone": BRAND["phone"],
            "url": BRAND["domain"],
            "openingHours": "Mo-Fr 08:00-18:00",
        }
    else:
        data = {"@context": "https://schema.org", "@type": "WebPage", "name": p["title"], "url": url}

    # BreadcrumbList nếu có
    bc = p.get("breadcrumb")
    if bc:
        bc_items = [{"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": BRAND["domain"] + "/"}]
        for i, (label, key) in enumerate(bc, start=2):
            item = {"@type": "ListItem", "position": i, "name": label}
            if key:
                item["item"] = BRAND["domain"] + url_of(key)
            bc_items.append(item)
        bc_schema = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": bc_items}
        return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n<script type="application/ld+json">{json.dumps(bc_schema, ensure_ascii=False)}</script>'

    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'

# ════════════════════════════════════════════════════════════
# HEADER / NAV
# ════════════════════════════════════════════════════════════
def build_nav(page_key: str, from_file: str) -> str:
    logo_src   = get_logo_src(from_file)
    cur_cluster = PAGES[page_key]["cluster"]

    links_html = ""
    for label, key in HEADER_NAV:
        dest    = rel_path(from_file, key)
        cluster = PAGES[key]["cluster"]
        active  = ' class="active"' if cluster == cur_cluster else ''
        links_html += f'<li><a href="{dest}"{active}>{label}</a></li>\n'

    start_href  = rel_path(from_file, HEADER_CTA_SECONDARY[0])
    contact_href = rel_path(from_file, HEADER_CTA_PRIMARY[0])
    home_href   = rel_path(from_file, "index")

    return f"""<header>
<nav class="site-nav" id="siteNav" role="navigation" aria-label="Điều hướng chính">
  <div class="nav-inner">
    <a href="{home_href}" class="nav-logo">
      <img src="{logo_src}" alt="Logo Tâm Đạo Y Quán" width="40" height="40" loading="lazy">
      <div>
        <div class="nav-logo-name">Tâm Đạo Y Quán</div>
        <div class="nav-logo-sub">Y học cổ truyền · Dưỡng sinh · Dinh dưỡng lâm sàng</div>
      </div>
    </a>
    <ul class="nav-links">{links_html}</ul>
    <div class="nav-actions">
      <a href="{start_href}" class="nav-btn-start">{HEADER_CTA_SECONDARY[1]}</a>
      <a href="{contact_href}" class="nav-btn-contact">{HEADER_CTA_PRIMARY[1]}</a>
    </div>
    <button class="nav-ham" id="navHam" aria-label="Mở menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>
</nav>
<div class="nav-mobile" id="navMobile" role="dialog" aria-modal="true" aria-label="Menu">
  <button class="nav-mobile-close" id="navClose" aria-label="Đóng">✕</button>
  {''.join(f'<a href="{rel_path(from_file,k)}">{label}</a>' for label,k in HEADER_NAV)}
  <div class="nav-mobile-btns">
    <a href="{start_href}" class="mb-s">{HEADER_CTA_SECONDARY[1]}</a>
    <a href="{contact_href}" class="mb-c">{HEADER_CTA_PRIMARY[1]}</a>
  </div>
</div>
</header>"""

# ════════════════════════════════════════════════════════════
# BREADCRUMB
# ════════════════════════════════════════════════════════════
def build_breadcrumb(page_key: str, from_file: str) -> str:
    bc = PAGES[page_key].get("breadcrumb")
    if not bc:
        return ""
    home_href = rel_path(from_file, "index")
    html = f'<div class="breadcrumb-bar"><nav aria-label="Breadcrumb"><span class="bc-item"><a href="{home_href}">Trang chủ</a></span>'
    for i, (label, key) in enumerate(bc):
        html += '<span class="bc-sep">›</span>'
        if key and i < len(bc) - 1:
            href = rel_path(from_file, key)
            html += f'<span class="bc-item"><a href="{href}">{label}</a></span>'
        else:
            html += f'<span class="bc-item active" aria-current="page">{label}</span>'
    return html + '</nav></div>'

# ════════════════════════════════════════════════════════════
# FOOTER
# ════════════════════════════════════════════════════════════
def build_footer(page_key: str, from_file: str) -> str:
    logo_src = get_logo_src(from_file)
    cols_html = ""
    for col_title, col_keys in FOOTER_COLS:
        items = ""
        for key in col_keys:
            href  = rel_path(from_file, key)
            label = PAGES[key]["title"].split(" – ")[0].split(" |")[0][:40]
            items += f'<li><a href="{href}">{label}</a></li>'
        cols_html += f'<div><div class="footer-col-title">{col_title}</div><ul class="footer-links">{items}</ul></div>'

    zalo = BRAND["zalo"]
    ht_href  = rel_path(from_file, "ht_hub")
    lh_href  = rel_path(from_file, "lh_hub")
    tn_href  = rel_path(from_file, "tn_hub")
    quiz_href = rel_path(from_file, "ht_quiz")

    return f"""<footer class="site-footer" role="contentinfo">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <div class="footer-brand-logo">
          <img src="{logo_src}" alt="Logo" width="44" height="44" loading="lazy">
          <div>
            <div class="footer-brand-name">Tâm Đạo Y Quán</div>
            <div class="footer-brand-sub">Y học cổ truyền · Dưỡng sinh · Dinh dưỡng lâm sàng</div>
          </div>
        </div>
        <p class="footer-tagline">"{BRAND['tagline']}"</p>
        <p class="footer-desc">Phòng khám y học cổ truyền cá nhân hóa tại Hà Nội. {BRAND['address_1']} · {BRAND['address_2']}</p>
      </div>
      {cols_html}
    </div>
    <div class="footer-bottom">
      <p class="footer-copy">© 2025 Tâm Đạo Y Quán · tamdaoyquan.com · {BRAND['phone']}</p>
      <p class="footer-disclaimer">Nội dung trên website mang tính tham khảo — không thay thế thăm khám và chỉ định điều trị của bác sĩ.</p>
    </div>
  </div>
</footer>
<div class="sticky-mb" role="navigation" aria-label="Liên hệ nhanh">
  <div class="sticky-btns">
    <a href="{zalo}" class="sb sb-z" target="_blank" rel="noopener">📱 Nhắn Zalo</a>
    <a href="{ht_href}" class="sb sb-c">🧭 Bắt đầu từ đâu</a>
  </div>
</div>"""

# ════════════════════════════════════════════════════════════
# SOFT CTA PANEL (3 hướng đi tiếp theo)
# ════════════════════════════════════════════════════════════
def build_soft_cta(from_file: str, paths: list) -> str:
    """
    paths: list of (page_key, icon, label, title, desc)
    """
    cards = ""
    for key, icon, label, desc in paths:
        href  = rel_path(from_file, key)
        title = PAGES[key]["title"].split(" – ")[0][:50]
        cards += f"""<a href="{href}" class="soft-cta-path">
  <div class="soft-cta-path-icon">{icon}</div>
  <div class="soft-cta-path-label">{label}</div>
  <div class="soft-cta-path-title">{title}</div>
  <div class="soft-cta-path-desc">{desc}</div>
  <div class="soft-cta-path-cta">Tìm hiểu →</div>
</a>"""
    return f"""<section class="section section--pale" aria-label="Bước tiếp theo">
  <div class="wrap">
    <div class="soft-cta-panel sr">
      <div class="section-header section-header--center" style="margin-bottom:var(--s6);">
        <div class="eyebrow">Bước tiếp theo</div>
        <h2 class="section-title" style="margin-top:8px;">Bạn muốn đi tiếp theo hướng nào?</h2>
      </div>
      <div class="soft-cta-grid">{cards}</div>
    </div>
  </div>
</section>"""

# ════════════════════════════════════════════════════════════
# RELATED LINKS (sidebar)
# ════════════════════════════════════════════════════════════
def build_related(page_key: str, from_file: str, title: str = "Đọc tiếp") -> str:
    keys = CROSS_LINKS.get(page_key, [])
    if not keys:
        return ""
    items = ""
    for k in keys[:6]:
        href  = rel_path(from_file, k)
        label = PAGES[k]["title"].split(" – ")[0][:45]
        items += f'<a href="{href}">→ {label}</a>'
    return f'<div class="related-block"><div class="related-title">{title}</div><div class="related-links">{items}</div></div>'

# ════════════════════════════════════════════════════════════
# AUTHOR BOX
# ════════════════════════════════════════════════════════════
def build_author_box(from_file: str) -> str:
    href = rel_path(from_file, "about_thu_phong")
    return f"""<div class="author-box">
  <div class="author-avatar">T</div>
  <div>
    <div class="author-name">Thu Phong</div>
    <div class="author-role">Chuyên gia YHCT · Tâm Đạo Y Quán</div>
    <p class="author-bio">Chuyên gia Y học cổ truyền với hơn 10 năm hành nghề theo hướng biện chứng luận trị và dưỡng sinh cá nhân hóa. <a href="{href}">Xem hồ sơ →</a></p>
  </div>
</div>"""

# ════════════════════════════════════════════════════════════
# DISCLAIMER
# ════════════════════════════════════════════════════════════
DISCLAIMER = '<div class="disclaimer">⚠️ Nội dung mang tính tham khảo và giáo dục — không thay thế thăm khám, chẩn đoán và chỉ định điều trị của bác sĩ có chuyên môn.</div>'

# ════════════════════════════════════════════════════════════
# PAGE HERO
# ════════════════════════════════════════════════════════════
def build_hero(h1: str, h1_em: str, sub: str, eyebrow: str = "",
               dark: bool = False, aria_id: str = "ph1") -> str:
    cls  = "page-hero" if dark else "page-hero page-hero--light"
    eye  = eyebrow or ""
    return f"""<section class="{cls}" aria-labelledby="{aria_id}">
  <div class="wrap">
    <div class="page-hero-inner">
      {f'<div class="eyebrow sr">{eye}</div>' if eye else ''}
      <h1 class="sr d1" id="{aria_id}">{h1}<br><em>{h1_em}</em></h1>
      <p class="page-hero-sub sr d2">{sub}</p>
    </div>
  </div>
</section>"""

# ════════════════════════════════════════════════════════════
# JAVASCRIPT
# ════════════════════════════════════════════════════════════
def build_script(from_file: str) -> str:
    js = asset_path(from_file, "js/site.js")
    return f'<script src="{js}" defer></script>\n</body>\n</html>'

# ════════════════════════════════════════════════════════════
# PAGE CONTENT REGISTRY
# Đây là nơi bạn thêm nội dung cho từng trang.
# Mỗi hàm nhận (page_key, from_file) và trả về HTML content.
# ════════════════════════════════════════════════════════════
def content_for(page_key: str, from_file: str) -> str:
    """
    Dispatch content generation theo page_key.
    Thêm hàm build_content_<key> để tùy chỉnh từng trang.
    Nếu chưa có content cụ thể, dùng placeholder template.
    """
    fn_name = f"content_{page_key}"
    if fn_name in CONTENT_REGISTRY:
        return CONTENT_REGISTRY[fn_name](from_file)
    # Fallback: placeholder với internal links
    return build_placeholder_content(page_key, from_file)

def build_placeholder_content(page_key: str, from_file: str) -> str:
    """Placeholder cho trang chưa có nội dung viết sẵn."""
    p = PAGES[page_key]
    related = build_related(page_key, from_file)
    cross = CROSS_LINKS.get(page_key, [])
    links_html = ""
    for k in cross[:8]:
        href  = rel_path(from_file, k)
        label = PAGES[k]["title"].split(" – ")[0]
        links_html += f'<li><a href="{href}">{label}</a></li>'

    return f"""<section class="section section--white">
  <div class="wrap-md">
    <div class="callout">
      <p>Nội dung trang này đang được xây dựng. Mọi liên kết nội bộ đã được cấu hình đúng.</p>
      <p><strong>URL production:</strong> <code>{p['url']}</code></p>
      <p><strong>Cluster:</strong> {p['cluster']} · <strong>Priority:</strong> {p['priority']}</p>
    </div>
    <div style="margin-top:var(--s5);">
      <h3 style="font-family:var(--f-serif);font-size:1.1rem;color:var(--ink);margin-bottom:var(--s3);">Liên kết nội bộ đã kết nối</h3>
      <ul style="display:flex;flex-direction:column;gap:6px;">{links_html}</ul>
    </div>
    {('<div style="margin-top:var(--s5);">' + related + '</div>') if related else ''}
    <div style="margin-top:var(--s5);">
      {build_author_box(from_file) if p['cluster'] in ('cam_nang','benh_ly') else ''}
    </div>
  </div>
</section>"""

# ════════════════════════════════════════════════════════════
# CONTENT REGISTRY
# Điền hàm nội dung thực cho từng trang ở đây.
# Pattern: CONTENT_REGISTRY["content_<page_key>"] = lambda from_file: "..."
# ════════════════════════════════════════════════════════════
CONTENT_REGISTRY = {}

def register(page_key):
    """Decorator để đăng ký hàm nội dung."""
    def decorator(fn):
        CONTENT_REGISTRY[f"content_{page_key}"] = fn
        return fn
    return decorator

# --- Import các file nội dung ---
# Bạn có thể tách nội dung ra nhiều file:
#   content_about.py, content_dv.py, content_benh_ly.py ...
# Và import chúng ở đây.
try:
    from content_about import *
except ImportError:
    pass
try:
    from content_dv import *
except ImportError:
    pass
try:
    from content_benh_ly import *
except ImportError:
    pass
try:
    from content_cam_nang import *
except ImportError:
    pass
try:
    from content_ho_tro import *
except ImportError:
    pass
try:
    from content_homepage import *
except ImportError:
    pass

# ════════════════════════════════════════════════════════════
# MAIN BUILD FUNCTION
# ════════════════════════════════════════════════════════════
def build_page(page_key: str) -> None:
    p         = PAGES[page_key]
    from_file = p["file"]
    out_path  = DIST_DIR / from_file
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # --- Assemble HTML ---
    parts = []
    parts.append(build_head(page_key, from_file))
    parts.append(build_jsonld(page_key))
    parts.append(build_nav(page_key, from_file))
    parts.append(build_breadcrumb(page_key, from_file))
    parts.append(content_for(page_key, from_file))

    # Thêm soft CTA mặc định nếu không phải homepage/hub chính
    if p["cluster"] not in ("homepage",) and p["priority"] != "P0":
        default_cta = _default_cta_for(page_key, from_file)
        if default_cta:
            parts.append(default_cta)

    parts.append(DISCLAIMER if p["cluster"] in ("cam_nang","benh_ly","dv") else "")
    parts.append(build_footer(page_key, from_file))
    parts.append(build_script(from_file))

    html = "\n".join(parts)
    out_path.write_text(html, encoding="utf-8")


def _default_cta_for(page_key: str, from_file: str) -> str:
    """CTA mặc định theo cluster."""
    cluster = PAGES[page_key]["cluster"]
    cta_map = {
        "about":    [("dv_hub","🌿","Dịch vụ","Tìm dịch vụ phù hợp"),
                     ("about_quy_trinh","📋","Quy trình","5 bước từ liên hệ đến đồng hành"),
                     ("lh_hub","💬","Liên hệ","Trao đổi trước qua Zalo")],
        "dv":       [("bl_hub","🔬","Hiểu bệnh","Hiểu cơ chế trước khi điều trị"),
                     ("dv_bat_dau","🧭","Bắt đầu","Chưa biết chọn dịch vụ nào?"),
                     ("lh_hub","💬","Liên hệ","Trao đổi trước không áp lực")],
        "benh_ly":  [("dv_hub","🌿","Dịch vụ","Hỗ trợ điều trị tại Tâm Đạo"),
                     ("cn_hub","📚","Cẩm nang","Đọc sâu hơn về vấn đề"),
                     ("ht_hub","🧭","Bắt đầu","Tìm điểm khởi đầu phù hợp")],
        "cam_nang": [("bl_hub","🔬","Hiểu bệnh","Góc nhìn YHHĐ và YHCT"),
                     ("cn_bat_dau","🌉","Hành động","Từ kiến thức sang bước tiếp"),
                     ("ht_quiz","🎯","Quiz","Tự soi thể trạng miễn phí")],
        "ho_tro":   [("about_quy_trinh","📋","Quy trình","Biết trước để không bất ngờ"),
                     ("dv_hub","🌿","Dịch vụ","Xem dịch vụ phù hợp"),
                     ("cn_tai_ve","📗","Tài nguyên","Cẩm nang miễn phí tải về")],
    }
    paths = cta_map.get(cluster)
    if not paths:
        return ""
    return build_soft_cta(from_file, paths)


def copy_assets() -> None:
    """Copy CSS, JS, images vào dist/assets/"""
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    (ASSETS_DIR / "css").mkdir(exist_ok=True)
    (ASSETS_DIR / "js").mkdir(exist_ok=True)
    (ASSETS_DIR / "img").mkdir(exist_ok=True)
    (ASSETS_DIR / "pdf").mkdir(exist_ok=True)

    css_src = BUILD_DIR / "global.css"
    js_src  = BUILD_DIR / "site.js"

    if css_src.exists():
        shutil.copy(css_src, ASSETS_DIR / "css" / "global.css")
    else:
        print("⚠️  global.css không tìm thấy — tạo file rỗng")
        (ASSETS_DIR / "css" / "global.css").write_text("/* Điền global.css vào đây */")

    if js_src.exists():
        shutil.copy(js_src, ASSETS_DIR / "js" / "site.js")
    else:
        print("⚠️  site.js không tìm thấy — tạo file rỗng")
        (ASSETS_DIR / "js" / "site.js").write_text("/* Điền site.js vào đây */")

    logo_img = BUILD_DIR / "assets" / "img" / "logo.png"
    if logo_img.exists():
        shutil.copy(logo_img, ASSETS_DIR / "img" / "logo.png")


def build_all() -> None:
    print(f"\n{'='*55}")
    print(f"  TÂM ĐẠO Y QUÁN — STATIC SITE BUILD")
    print(f"  Bắt đầu: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*55}\n")

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    copy_assets()

    errors = []
    for i, (key, p) in enumerate(PAGES.items(), 1):
        try:
            build_page(key)
            status = "✓"
        except Exception as e:
            status = f"✗ ERROR: {e}"
            errors.append((key, str(e)))
        print(f"  [{i:3d}/{len(PAGES)}] {status} {p['file']}")

    print(f"\n{'='*55}")
    print(f"  HOÀN THÀNH: {len(PAGES) - len(errors)}/{len(PAGES)} trang")
    if errors:
        print(f"  LỖI ({len(errors)}):")
        for key, err in errors:
            print(f"    {key}: {err}")
    print(f"  Output: {DIST_DIR}")
    print(f"{'='*55}\n")


if __name__ == "__main__":
    build_all()
