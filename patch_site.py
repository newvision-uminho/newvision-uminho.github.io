# Applies the latest design fixes to the published site (run by the deploy workflow).
import glob, re
CSS = r""".tagbar{display:flex;gap:8px;align-items:center;margin:8px 0 28px;flex-wrap:wrap;background:none;padding:0;border-radius:0;color:inherit}
.tagbar span{background:#1E6F63;color:#fff;font-size:12px;font-weight:600;padding:7px 14px;border-radius:999px;white-space:nowrap}
.tagbar i{display:none}
/* ---------- Mobile polish ---------- */
@media (max-width:600px){
 .wrap{width:calc(100% - 40px)}
 .section{padding:56px 0}
 .section-head{margin-bottom:28px}
 .hero{padding:52px 0 44px}
 .hero .wrap{gap:36px}
 .hero h1{font-size:34px}
 .orbit{width:min(240px,62vw)}
 .orbit .tag span{font-size:13px;padding:6px 14px}
 .page-hero{padding:52px 0 44px}
 .page-hero p,.sx-hero-text p{font-size:16px}
 .sx-hero{padding-top:52px}
 .sx-hero h1{font-size:38px;margin-bottom:16px}
 .sx-stats-wrap{margin-top:36px;padding:22px 0 36px}
 .sx-stats{gap:26px 0}
 .sx-stat b{font-size:36px;margin-bottom:8px}
 .sx-stat span{font-size:13px}
 .mv-hero{padding-bottom:44px}
 .connect{padding:56px 0}
 .newsletter{padding:20px 16px;border-radius:18px}
 .form-card{padding:20px 14px;border-radius:18px}
 .form-card h3{margin:2px 4px 14px}
 .msform-link{margin-top:8px}
 /* product grid: two per row */
 .products{grid-template-columns:repeat(2,minmax(0,1fr))}
 .product{padding-bottom:16px;border-bottom:1px solid #fff}
 .product:nth-child(2n){border-right:0}
 .product .img{height:190px}
 .product .img .prod,.product .img .slide.prod{inset:30px 10px 30px;width:calc(100% - 20px);height:calc(100% - 60px)}
 .product .badge{top:10px;left:10px;font-size:11px}
 .product .meta{padding:10px 12px 0;font-size:13px;line-height:1.35}
 /* home mission cards: closed boxes when stacked */
 .cap{border-bottom:2px solid var(--rust);border-radius:18px;padding:22px 22px 18px}
 /* audio chapters */
 .chapter{grid-template-columns:34px 1fr;gap:4px 12px;padding:18px 18px 20px;align-items:start}
 .chapter .no{font-size:22px;line-height:1.2}
 .chapter > a.btn{grid-column:2;justify-self:start;margin-top:10px}
 /* cards & panels */
 .sx-goal{padding:24px 22px}
 .sx-goal-top{margin-bottom:14px}
 .sx-ico{width:46px;height:46px}
 .sx-problem{gap:28px}
 .sx-photo{border-radius:18px}
 .sx-quote{margin:20px 0;font-size:19px}
 .sx-cycle{gap:30px 14px}
 .sx-node{width:70px;height:70px;margin-bottom:14px}
 .sx-node svg{width:28px;height:28px}
 .sx-step h3{font-size:17px}
 .sx-step p{font-size:14px}
 .sx-loop{margin-top:32px;font-size:14px;border-radius:16px;padding:10px 16px}
 .sx-sdg-wrap{gap:36px}
 .sx-sdg{padding:14px 16px;gap:14px}
 .sx-sdg-n{width:44px;height:44px;font-size:20px;line-height:44px}
 .sx-sdg-fig{padding:18px 12px 20px;border-radius:18px}
 .sx-grid{gap:5px}
 .sx-cta{padding:48px 0}
 .sx-cta .wrap{gap:22px}
 .sx-cta-btn{width:100%;text-align:center;justify-content:center}
 .mv-pair{gap:18px}
 .mv-panel{padding:28px 22px;border-radius:20px}
 .mv-ico{top:24px;right:22px;width:46px;height:46px}
 .mv-statement{font-size:20px}
 .mv-team{margin-top:36px;border-radius:18px}
 .px-group{margin-top:36px}
 .px-group-head h3{font-size:20px}
 .px-cards{gap:16px}
 .px-logo{aspect-ratio:2/1}
 .px-body{padding:18px 20px 22px}
 footer.site{padding:28px 0}
 .logo-big img{width:min(260px,80%)}
 .connect h2{font-size:30px}
}
"""
for f in glob.glob("_site/**/*.html", recursive=True):
    h = open(f, encoding="utf-8").read()
    if "/* ---------- Mobile polish" not in h:
        h = h.replace("</style>", CSS + "</style>", 1)
    h = re.sub(r'\s*<div class="swatches"[^>]*>.*?</div>', "", h, flags=re.S)
    h = re.sub(r'\s*<div class="pdp-colours">.*?<div class="pdp-sw"></div></div>', "", h, flags=re.S)
    h = re.sub(r"\n[^\n]*\$\('\.pdp-sw'\)[^\n]*", "", h)
    open(f, "w", encoding="utf-8").write(h)
print("patched")
