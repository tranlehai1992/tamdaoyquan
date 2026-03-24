"""
content_shared.py — Components tái sử dụng cho tất cả clusters
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_site import rel_path, build_hero, build_related, build_author_box, DISCLAIMER, build_soft_cta
from site_config import PAGES, BRAND

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:11px;height:11px;"><polyline points="9,18 15,12 9,6"/></svg>'
ICON = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">{d}</svg>'

def card_link(href, text):
    return f'<a href="{href}" class="card-link">{text} {ARROW}</a>'

def hub_card(href, icon_html, title, desc, link_text="Xem thêm", icon_cls=""):
    return f'''<a href="{href}" class="card" style="text-decoration:none;color:inherit;">
  <div class="card-icon {icon_cls}">{icon_html}</div>
  <div class="card-title">{title}</div>
  <p class="card-desc">{desc}</p>
  <div class="card-link">{link_text} {ARROW}</div>
</a>'''

def dv_cross(from_file, dv_key, bl_key, extra=None):
    """CTA cross-link từ disease/service page"""
    dv_href = rel_path(from_file, dv_key) if dv_key else None
    bl_href = rel_path(from_file, bl_key) if bl_key else None
    lh_href = rel_path(from_file, "lh_hub")
    paths = []
    if dv_key: paths.append((dv_key,"🌿","Dịch vụ","Xem hỗ trợ điều trị tại Tâm Đạo"))
    if bl_key: paths.append((bl_key,"🔬","Hiểu bệnh","Đọc sâu hơn về vấn đề này"))
    if extra: paths.extend(extra)
    paths.append(("lh_hub","💬","Liên hệ","Trao đổi trước — không áp lực"))
    return build_soft_cta(from_file, paths[:3])

def page_hero_light(h1, em, sub, eyebrow="Dịch vụ"):
    return build_hero(h1, em, sub, eyebrow=eyebrow, dark=False)

def page_hero_dark(h1, em, sub, eyebrow=""):
    return build_hero(h1, em, sub, eyebrow=eyebrow, dark=True)

def faq_block(items):
    """items: list of (question, answer)"""
    html = '<div class="faq-list">'
    for q, a in items:
        html += f'''<div class="faq-item">
  <button class="faq-question">{q}<span class="faq-icon">+</span></button>
  <div class="faq-answer"><p>{a}</p></div>
</div>'''
    return html + '</div>'

def stepper_block(steps):
    """steps: list of (title, desc, active=False)"""
    html = '<div class="stepper">'
    for i, (title, desc) in enumerate(steps, 1):
        active = ' active' if i == 1 else ''
        html += f'''<div class="stepper-step{active}">
  <div class="stepper-num">{i}</div>
  <div><h4>{title}</h4><p>{desc}</p></div>
</div>'''
    return html + '</div>'

def pros_cons(pros, cons, pros_title="Phù hợp khi", cons_title="Chưa phù hợp khi"):
    p = "".join(f'<li style="display:flex;gap:8px;font-size:.85rem;color:var(--ink-2);"><span style="color:var(--sage);">✓</span>{x}</li>' for x in pros)
    c = "".join(f'<li style="display:flex;gap:8px;font-size:.85rem;color:var(--ink-2);"><span style="color:var(--red-mid);">·</span>{x}</li>' for x in cons)
    return f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:var(--s4);" class="sr d1">
  <div style="background:var(--sage-lt);border:1px solid rgba(58,90,50,.2);border-radius:var(--r-lg);padding:var(--s5);">
    <div class="eyebrow eyebrow--sage" style="margin-bottom:var(--s3);">✓ {pros_title}</div>
    <ul style="display:flex;flex-direction:column;gap:10px;">{p}</ul>
  </div>
  <div style="background:var(--red-lt);border:1px solid rgba(141,44,29,.2);border-radius:var(--r-lg);padding:var(--s5);">
    <div class="eyebrow eyebrow--red" style="margin-bottom:var(--s3);">⚠ {cons_title}</div>
    <ul style="display:flex;flex-direction:column;gap:10px;">{c}</ul>
  </div>
</div>'''

def zalo_cta_card_dark():
    return f'''<div class="card" style="background:var(--ink);border-color:transparent;">
  <div style="font-size:.72rem;color:rgba(184,135,42,.6);font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px;">Cần hỗ trợ?</div>
  <p style="font-size:.82rem;color:rgba(239,231,212,.6);margin-bottom:var(--s3);">Nhắn Zalo mô tả ngắn — được định hướng sơ bộ không áp lực.</p>
  <a href="{BRAND['zalo']}" class="btn btn-ink-inv" style="width:100%;justify-content:center;font-size:.78rem;" target="_blank">Nhắn Zalo {BRAND['phone']} →</a>
</div>'''

def tag_row(*tags):
    return '<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:var(--s3);">' + \
           ''.join(f'<span class="tag tag--cream">{t}</span>' for t in tags) + '</div>'

def section_wrap(content, bg="section--white"):
    return f'<section class="section {bg}"><div class="wrap-md">{content}</div></section>'

def two_col(left, right, cols="1fr 320px", gap="var(--s8)"):
    return f'<div style="display:grid;grid-template-columns:{cols};gap:{gap};align-items:start;">{left}{right}</div>'
