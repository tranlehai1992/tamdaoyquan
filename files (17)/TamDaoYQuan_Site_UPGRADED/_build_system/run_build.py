#!/usr/bin/env python3
"""
run_build.py — Dùng script này thay vì chạy build_site.py trực tiếp.
Chạy: python3 run_build.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

# Import build_site AS A MODULE (not __main__)
import build_site

# Now import all content modules - they register into the SAME CONTENT_REGISTRY
import content_shared
import content_about
import content_dv
import content_benh_ly
import content_cam_nang
import content_ho_tro
import content_homepage

print(f"Content registry loaded: {len(build_site.CONTENT_REGISTRY)} pages")
print(f"Placeholder check: about_thu_phong = {'content_about_thu_phong' in build_site.CONTENT_REGISTRY}")

# Run the build
build_site.build_all()
