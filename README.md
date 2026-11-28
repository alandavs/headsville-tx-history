# Headsville, Texas — local history site

A static site about the vanished community of Headsville on the Robertson–Limestone county line near Kosse, Texas.

- `src/` — generator (`build.py`, `content.py`), static CSS/JS, `tools/build_images.py` (image compression) and `tools/warp_topo.py` (georeferences the 1966 USGS GeoPDFs into the Leaflet overlay).
- `site/` — generated output, published with GitHub Pages.

Build: `python3 src/tools/build_images.py && python3 src/build.py` (research files are expected in `/workspace/headsville-research`).

Every fact is cited on the page where it appears; see `site/sources.html`. Archaeological site positions are approximate estimates from published report figures; the reports withhold exact coordinates. Many sites are on private land or inside the Kosse Mine area, so please don't trespass. Images remain the property of their credited owners.
