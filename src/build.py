# -*- coding: utf-8 -*-
"""Bygger tjekrabatkode.dk som statisk site -> /home/claude/brk/out
Kør:  python3 src/build.py
"""
import json, os, re, shutil, glob, hashlib, datetime, html
from jinja2 import Environment, FileSystemLoader, select_autoescape
from model import load, CATS, CAT_SLUG, UPDATED, PARTNER_ID

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("OUT_DIR", f"{ROOT}/out/site")
SITE = "https://tjekrabatkode.dk"
NAME = "Tjekrabatkode.dk"
EMAIL = "kontakt@tjekrabatkode.dk"
OWNER = ""          # E-E-A-T: udfyld med dit navn (vises på Om os + forfatterboks)
CVR = ""            # udfyld hvis du har CVR
DATA_DATE = datetime.date.fromisoformat(UPDATED)          # hvornår koderne sidst er hentet fra Partner-ads
TODAY = max(datetime.date.today(), DATA_DATE)             # bruges til udløb og måned i titler (daglig genbygning)
MONTHS = ["januar","februar","marts","april","maj","juni","juli","august","september","oktober","november","december"]
MONTH = f"{MONTHS[TODAY.month-1]} {TODAY.year}"
MONTH_CAP = MONTH[0].upper() + MONTH[1:]
DATE_DK = f"{DATA_DATE.day}. {MONTHS[DATA_DATE.month-1]} {DATA_DATE.year}"
PALETTE = ["#0a7d4f","#1d4ed8","#9333ea","#db2777","#ea580c","#0891b2","#4f46e5","#b45309","#15803d","#be123c","#0f766e","#7c3aed","#c2410c","#0369a1"]

# ---------- indhold fra agenterne ----------
CONTENT = {}
for f in glob.glob(f"{ROOT}/data/content/*.json"):
    CONTENT.update(json.load(open(f, encoding="utf-8")))

RABAT = json.load(open(f"{ROOT}/data/rabat.json", encoding="utf-8"))
KEEP_TLD = {"Dating.dk", "Senior.dk", "VVS.dk", "Fiskegrej.dk"}   # uden .dk bliver navnet et almindeligt ord

def brand(name):
    """Brandnavn uden domæneendelse – det folk søger på."""
    return name if name in KEEP_TLD else re.sub(r"\.(dk|com|nu|eu|net|de)$", "", name, flags=re.I)

def pick(slug, options, salt=""):
    """Fast, men forskelligt valg pr. butik, så siderne ikke er bygget 1:1."""
    return options[int(hashlib.md5((slug + salt).encode()).hexdigest(), 16) % len(options)]

def color(slug):
    return PALETTE[int(hashlib.md5(slug.encode()).hexdigest(), 16) % len(PALETTE)]

def initials(name):
    n = re.sub(r"\.(dk|com|eu)$", "", name, flags=re.I)
    parts = [p for p in re.split(r"[\s\-&]+", n) if p]
    if len(parts) >= 2 and len(parts[0]) <= 12:
        return (parts[0][0] + parts[1][0]).upper()
    return n[:2].upper() if len(n) > 1 else n.upper()

def active(c):
    return c["expires"] is None or datetime.date.fromisoformat(c["expires"]) >= TODAY

def score(c):
    v = c["value"]
    m = re.match(r"(\d+)%", v)
    if m: return 100 + int(m.group(1))
    m = re.match(r"(\d+) kr", v)
    if m: return 100 + int(m.group(1)) / 10
    if "fragt" in v.lower(): return 60
    if c["kind"] == "code": return 50
    return 10

def rank(c):
    # rigtige koder før tilbud uden kode
    return score(c) - (70 if c["kind"] == "deal" else 0)

def value_parts(v):
    """'15%' -> ('15%','rabat'), '100 kr.' -> ('100 kr.','rabat'), 'Fri fragt' -> ('Fri','fragt')"""
    if re.match(r"[\d\-]+%$", v): return v, "rabat"
    if v == "Gave": return "Gratis", "gave"
    if v == "3 for 2": return "3 for 2", "tilbud"
    if v == "Deal": return "Ugens", "deal"
    if re.match(r"\d+ kr\.?$", v): return v.replace(".", ""), "rabat"
    if v.lower() == "fri fragt": return "Fri", "fragt"
    if v.lower() == "gratis": return "Gratis", "tilbud"
    if v.lower() == "outlet": return "Outlet", "rabat"
    return "Kode", "rabat"

def exp_text(c):
    if not c["expires"]: return "Løbende"
    d = datetime.date.fromisoformat(c["expires"])
    return f"Udløber {d.day}. {MONTHS[d.month-1]}"

stores = load()
for s in stores:
    s["codes"] = sorted([c for c in s["codes"] if active(c)], key=rank, reverse=True)
    for i, c in enumerate(s["codes"]):
        c["id"] = f"{s['slug']}-{i+1}"
        c["vp"] = value_parts(c["value"])
        c["exp_text"] = exp_text(c)
    s["color"] = color(s["slug"])
    s["brand"] = brand(s["name"])
    s["rabat"] = RABAT.get(s["slug"], "")
    s["ini"] = initials(s["name"])
    s["logo"] = f"/assets/logos/{s['slug']}.png" if os.path.exists(f"{ROOT}/src/assets/logos/{s['slug']}.png") else ""
    s["n_codes"] = sum(1 for c in s["codes"] if c["kind"] == "code")
    s["best"] = s["codes"][0] if s["codes"] else None
    b = s["best"]
    s["best_label"] = (b["value"] + (" rabat" if re.match(r"\d", b["value"]) else "")) if b and b["value"] not in ("Rabat",) else ("Rabatkode" if b else "")
    s["content"] = CONTENT.get(s["slug"], {})
    s["url"] = f"/rabatkode/{s['slug']}/"
    fixed = next((c for c in s["codes"] if c["kind"] == "code" and not c["expires"]), None)   # fast kode uden udløb -> stabil titel
    s["fixed"] = fixed
    s["h1v"] = fixed["value"] if fixed and re.match(r"\d", fixed["value"]) else ""
    s["indexable"] = bool(s["codes"])   # sider uden kode/tilbud får noindex og holdes ude af sitemap, til de har noget

stores.sort(key=lambda s: s["name"].lower())
by_slug = {s["slug"]: s for s in stores}
cats = {}
for s in stores:
    cats.setdefault(s["cat"], []).append(s)
cat_list = sorted([dict(name=c, slug=CAT_SLUG[c], stores=v, n_codes=sum(x["n_codes"] for x in v)) for c, v in cats.items()], key=lambda c: -len(c["stores"]))
all_offers = [(s, c) for s in stores for c in s["codes"]]
code_offers = sorted([(s, c) for s, c in all_offers if c["kind"] == "code"], key=lambda x: -score(x[1]))
N_OFFER_STORES = sum(1 for s in stores if s["codes"])
expiring = sorted([(s, c) for s, c in all_offers if c["expires"]], key=lambda x: x[1]["expires"])
N_CODES = len(code_offers)
N_STORES = len(stores)

env = Environment(loader=FileSystemLoader(f"{ROOT}/src/templates"), autoescape=select_autoescape(["html"]), trim_blocks=True, lstrip_blocks=True)
env.filters["json"] = lambda o: json.dumps(o, ensure_ascii=False)
G = dict(SITE=SITE, NAME=NAME, EMAIL=EMAIL, OWNER=OWNER, CVR=CVR, MONTH=MONTH, MONTH_CAP=MONTH_CAP, DATE_DK=DATE_DK, UPDATED=UPDATED,
         YEAR=TODAY.year, cat_list=cat_list, N_CODES=N_CODES, N_STORES=N_STORES, N_OFFER_STORES=N_OFFER_STORES, stores=stores)
env.globals.update(G)

urls = []
def write(path, tpl, priority="0.6", sitemap=True, **ctx):
    if len(ctx.get("desc","")) > 158: ctx["desc"] = ctx["desc"][:154].rsplit(" ",1)[0] + "…"
    html_ = env.get_template(tpl).render(path=path, **ctx)
    html_ = re.sub(r"\n\s*\n+", "\n", html_)
    fp = OUT + path + ("index.html" if path.endswith("/") else "")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(html_)
    if sitemap and not ctx.get("noindex"):
        urls.append((path, priority))

def crumbs(*items):
    return [("Forside", "/")] + list(items)

def ld_breadcrumb(cr):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(cr)]}

def ld_faq(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": q["a"]}} for q in faq]}

ORG = {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org", "name": NAME, "url": SITE + "/",
       "logo": SITE + "/assets/logo.png", "email": EMAIL}
WEBSITE = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "name": NAME, "url": SITE + "/",
           "inLanguage": "da-DK", "publisher": {"@id": SITE + "/#org"}}

# ---------- reset ----------
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT)
shutil.copytree(f"{ROOT}/src/assets", f"{OUT}/assets")
for f in glob.glob(f"{ROOT}/src/static/*") + glob.glob(f"{ROOT}/src/static/.*"):
    shutil.copy(f, OUT)

# søgeindeks
idx = [[s["name"], s["slug"], s["best_label"], s["cat"]] for s in stores]
open(f"{OUT}/assets/stores.js", "w", encoding="utf-8").write("window.BRK_STORES=" + json.dumps(idx, ensure_ascii=False, separators=(",", ":")) + ";")

# ---------- forside ----------
home_faq = [
 {"q": "Hvor kommer rabatkoderne fra?", "a": f"Alle rabatkoder på {NAME} kommer direkte fra butikkerne selv. Butikkerne udsender koderne til os gennem affiliate-netværket Partner-ads, og vi lægger dem på siden med de betingelser, butikken har oplyst. Vi skriver aldrig koder af fra andre sider."},
 {"q": "Hvordan bruger jeg en rabatkode?", "a": "Klik på 'Vis rabatkode'. Koden bliver kopieret automatisk, og butikken åbner i en ny fane. Læg dine varer i kurven, find feltet 'Rabatkode' eller 'Gavekort/rabatkode' ved betalingen, indsæt koden og tjek at rabatten bliver trukket fra, før du betaler."},
 {"q": "Hvorfor virker min rabatkode ikke?", "a": "De mest almindelige årsager er minimumskøb, at koden ikke gælder nedsatte varer, at den kun gælder første køb, eller at den er udløbet. Læs betingelserne under koden. Mange butikker skelner også mellem store og små bogstaver."},
 {"q": "Koster det noget at bruge siden?", "a": f"Nej. {NAME} er gratis. Vi kan få en provision fra butikken, når du handler via vores links. Det ændrer ikke prisen for dig, og det påvirker ikke hvilke koder vi viser."},
 {"q": "Hvor ofte bliver koderne opdateret?", "a": f"Vi gennemgår koderne løbende, og udløbne koder fjernes automatisk på deres slutdato. Seneste opdatering: {DATE_DK}."},
]
write("/", "home.html", priority="1.0",
      title="Rabatkoder fra danske webshops – udsendt af butikkerne selv",
      desc=f"{N_CODES} aktive rabatkoder og tilbud, udsendt af butikkerne selv. Klik, kopiér og brug koden i kurven. Opdateret {DATE_DK}.",
      top=code_offers[:12], expiring=expiring[:6], faq=home_faq,
      ld=[ORG, WEBSITE, ld_faq(home_faq)])

# ---------- butikssider ----------
for s in stores:
    c = s["content"]
    cr = crumbs((s["cat"], f"/kategori/{s['cat_slug']}/"), (f"{brand(s['name'])} rabatkode", s["url"]))
    best = s["best"]
    n = s["n_codes"]
    def dk(d):
        d = datetime.date.fromisoformat(d); return f"{d.day}. {MONTHS[d.month-1]}"
    B = s["brand"]
    lc = lambda x: x[0].lower() + x[1:]
    fx = s["fixed"]
    if fx and B.lower() not in fx["title"].lower():
        title = f"{B} rabatkode: {fx['title']}"
    elif s["n_codes"]:
        title = f"{B} rabatkode: aktive koder fra butikken"
    elif best:
        title = f"{B} rabatkode og tilbud"
    else:
        title = f"{B} rabatkode"
    sl = s["slug"]
    if best and best["kind"] == "code":
        exp = pick(sl, [f" Den gælder til og med {dk(best['expires'])}.", f" Sidste dag er {dk(best['expires'])}.", f" Koden udløber {dk(best['expires'])}."], "e") if best["expires"] else pick(sl, [" Butikken har ikke sat en slutdato på.", " Koden har ingen fast slutdato.", " Den løber indtil videre.", ""], "e")
        more = pick(sl, [f" I alt ligger der {n} koder her på siden.", f" Der er {n} aktive koder at vælge imellem.", f" Butikken har {n} koder ude lige nu."], "m") if n > 1 else ""
        answer = pick(sl, [
            f"Ja. Den aktuelle kode giver {lc(best['title'])}.{exp}{more}",
            f"Ja, {B} har en aktiv kode: {lc(best['title'])}.{exp}{more}",
            f"Der er en kode til {B} lige nu. Den giver {lc(best['title'])}.{exp}{more}",
            f"Ja. Med koden får du {lc(best['title'])}.{exp}{more}"], "a") + f" Tjekket {DATE_DK}."
    elif best:
        answer = pick(sl, [
            f"Ikke en kode, men et tilbud: {lc(best['title'])}. Det kræver ingen rabatkode.",
            f"{B} har ingen rabatkode ude lige nu. Til gengæld gælder dette uden kode: {lc(best['title'])}.",
            f"Nej, men butikken har et tilbud, der ikke kræver kode: {lc(best['title'])}."], "a") + f" Tjekket {DATE_DK}."
    else:
        answer = f"Nej. {B} har ikke udsendt en rabatkode, der gælder pr. {DATE_DK}."
    faq_q = pick(sl, [f"Har {B} en rabatkode lige nu?", f"Findes der en rabatkode til {B}?", f"Kan jeg få rabat hos {B}?", f"Hvilken rabatkode virker hos {B}?"], "q")
    h_rabat = pick(sl, [f"Sådan virker rabatkoden hos {B}", f"Det dækker {B}-koden", f"Vilkår for rabatten hos {B}", f"Det skal du vide om {B}-rabatten", f"Få mest ud af din {B} rabatkode"], "h") if s["n_codes"] else pick(sl, [f"Sådan får du rabat hos {B} uden kode", f"Tilbuddet hos {B}", f"Rabat hos {B} uden rabatkode"], "h")
    h_about = pick(sl, [f"Om {B}", f"Hvad sælger {B}?", f"Kort om {B}", f"{B} kort fortalt"], "o")
    h_tips = pick(sl, [f"Værd at vide, før du handler hos {B}", f"Før du bestiller hos {B}", f"Købsråd til {B}", f"Tips til dit køb hos {B}"], "t")
    h_faq = pick(sl, [f"Spørgsmål og svar om {B}", f"Ofte stillede spørgsmål om {B}", f"{B}: spørgsmål og svar"], "f")
    first = re.split(r"(?<=[.!?])\s", s["desc"])[0]
    desc = (f"{B} rabatkode: {best['title']}. {(s['rabat'] or first).split('. ')[0]}." if best else f"{B} har ingen aktiv rabatkode lige nu. {first}").replace("..", ".")
    faq = [{"q": faq_q, "a": answer + (f" {best['terms']}" if best and best.get("terms") else "")}]
    faq += [q for q in (c.get("faq") or []) if not re.search(r"rabatkode", q["q"], re.I)][:2]
    terms_hint = next((x["terms"] for x in s["codes"] if x["kind"] == "code" and x.get("terms")), "")
    related = [x for x in cats[s["cat"]] if x is not s]
    related = sorted(related, key=lambda x: -x["n_codes"])[:8]
    if len(related) < 6:
        related += [x for x in sorted(stores, key=lambda x: -x["n_codes"]) if x is not s and x not in related][:6 - len(related)]
    ld = [ORG, ld_breadcrumb(cr), ld_faq(faq), {
        "@context": "https://schema.org", "@type": "WebPage", "name": title, "url": SITE + s["url"], "inLanguage": "da-DK",
        "dateModified": UPDATED, "isPartOf": {"@id": SITE + "/#website"},
        "about": {"@type": "Organization", "name": s["name"], "url": "https://" + s["host"]}}]
    write(s["url"], "store.html", priority="0.8", s=s, c=c, faq=faq, crumbs=cr, related=related, title=title, desc=desc, ld=ld,
          answer=answer, terms_hint=terms_hint, faq_q=faq_q, h_rabat=h_rabat, h_about=h_about, h_tips=h_tips, h_faq=h_faq, noindex=not s["indexable"])

# ---------- kategorier ----------
for cat in cat_list:
    cr = crumbs((cat["name"], f"/kategori/{cat['slug']}/"))
    offers = sorted([(s, c) for s in cat["stores"] for c in s["codes"]], key=lambda x: -score(x[1]))
    no_code = [s for s in cat["stores"] if not s["codes"]]
    write(f"/kategori/{cat['slug']}/", "category.html", priority="0.7", cat=cat, offers=offers, no_code=no_code, crumbs=cr, noindex=not offers,
          title=f"Rabatkoder til {cat['name'].lower()}",
          desc=f"{len(offers)} aktive rabatkoder og tilbud inden for {cat['name'].lower()}, bl.a. fra {', '.join(dict.fromkeys(x[0]['name'] for x in offers[:6]))}. Opdateret {DATE_DK}." if offers else f"Butikker inden for {cat['name'].lower()}.",
          ld=[ORG, ld_breadcrumb(cr)])

# ---------- alle butikker ----------
groups = {}
for s in stores:
    k = s["name"][0].upper()
    k = k if k.isalpha() else "#"
    groups.setdefault(k, []).append(s)
cr = crumbs(("Alle butikker", "/butikker/"))
write("/butikker/", "stores.html", priority="0.7", groups=sorted(groups.items()), crumbs=cr,
      title="Alle butikker A-Å",
      desc=f"Oversigt over alle {N_STORES} butikker med rabatkoder og tilbud på {NAME}. Find din butik fra A til Å.",
      ld=[ORG, ld_breadcrumb(cr)])

# ---------- Black Friday / Cyber Monday ----------
bf_faq = [
 {"q": f"Hvornår er Black Friday {TODAY.year}?", "a": f"Black Friday faldt fredag den 27. november {TODAY.year}, og Cyber Monday er mandag den 30. november {TODAY.year}. Mange butikker kører 'Black Week' hele uge 48."},
 {"q": "Kan man bruge rabatkoder oven i Black Friday-priser?", "a": "Det afhænger af butikken. Nogle koder gælder oveni nedsatte priser, andre gælder kun fuldpris-varer. Betingelserne står under hver kode."},
 {"q": "Hvordan undgår jeg falske Black Friday-tilbud?", "a": "Sammenlign med prisen før kampagnen, brug prissammenligning, og vær skeptisk over for 'før-priser' der kun har gældt kort tid. Handl gerne hos e-mærkede butikker."}]
cr = crumbs((f"Black Friday & Cyber Monday {TODAY.year}", "/black-friday-rabatkoder/"))
write("/black-friday-rabatkoder/", "landing.html", priority="0.9", crumbs=cr, faq=bf_faq,
      h1=f"Black Friday & Cyber Monday rabatkoder {TODAY.year}",
      lead=f"Alle aktive rabatkoder lige nu – med de kampagnekoder der udløber først øverst. Opdateret {DATE_DK}.",
      offers=expiring + [x for x in code_offers if not x[1]["expires"]],
      title=f"Black Friday og Cyber Monday rabatkoder {TODAY.year}",
      desc=f"Black Week, Black Friday og Cyber Monday {TODAY.year}: aktive rabatkoder direkte fra butikkerne. Koder med kort udløb vist først.",
      ld=[ORG, ld_breadcrumb(cr), ld_faq(bf_faq)])

# ---------- statiske sider ----------
for slug, tpl, t, d in [
    ("om-os", "about.html", f"Om {NAME} – sådan finder og tjekker vi rabatkoder", f"Hvem står bag {NAME}, hvor koderne kommer fra, og hvordan vi arbejder redaktionelt."),
    ("saadan-tjener-vi-penge", "money.html", "Sådan tjener vi penge – annoncelinks forklaret", "Åbenhed om affiliate-links: hvordan siden finansieres, og hvad det betyder for dig."),
    ("privatlivspolitik", "privacy.html", "Privatlivs- og cookiepolitik", f"Sådan behandler {NAME} data og cookies."),
    ("kontakt", "contact.html", f"Kontakt {NAME}", "Tip os om en kode, meld en kode der ikke virker, eller kontakt os som butik."),
    ("saadan-bruger-du-en-rabatkode", "guide.html", "Sådan bruger du en rabatkode – trin for trin (+ hvis den ikke virker)", "Guide: find, kopiér og indsæt rabatkoden korrekt. Plus de 7 hyppigste grunde til at en rabatkode ikke virker."),
]:
    cr = crumbs((t.split(" – ")[0], f"/{slug}/"))
    write(f"/{slug}/", tpl, priority="0.4", crumbs=cr, title=t, desc=d, ld=[ORG, ld_breadcrumb(cr)])

write("/404.html", "404.html", sitemap=False, title="Siden findes ikke", desc="Siden blev ikke fundet.", ld=[])

# ---------- sitemap / robots ----------
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p, pr in urls:
    sm.append(f"<url><loc>{SITE}{p}</loc><lastmod>{UPDATED}</lastmod><priority>{pr}</priority></url>")
sm.append("</urlset>")
open(f"{OUT}/sitemap.xml", "w").write("\n".join(sm))
open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nDisallow: /*?kode=\n\nSitemap: {SITE}/sitemap.xml\n")
llms = [f"# {NAME}", "", f"> Dansk rabatkodeside. Alle koder er udsendt af butikkerne selv via affiliate-netværket Partner-ads. Senest opdateret {DATE_DK}.", "",
        "## Butikker med aktiv rabatkode eller tilbud", ""]
for s in stores:
    if s["codes"]:
        llms.append(f"- [{s['name']} rabatkode]({SITE}{s['url']}): {s['best']['title']} ({s['best']['exp_text'].lower()})")
llms += ["", "## Om sitet", "", f"- [Om os]({SITE}/om-os/)", f"- [Sådan tjener vi penge]({SITE}/saadan-tjener-vi-penge/)", f"- [Sådan bruger du en rabatkode]({SITE}/saadan-bruger-du-en-rabatkode/)"]
open(f"{OUT}/llms.txt", "w", encoding="utf-8").write("\n".join(llms) + "\n")
print(f"Indekserbare butikssider: {N_OFFER_STORES}/{N_STORES}")
print(f"Logoer: {sum(1 for s in stores if s['logo'])}/{N_STORES}")
print(f"OK: {len(urls)} sider, {N_STORES} butikker, {N_CODES} koder, indhold for {sum(1 for s in stores if s['content'])}/{N_STORES}")
