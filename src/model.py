import re, sys, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'data'))
from stores import APPROVED, CODES, PARTNER_ID, UPDATED

CATS = ["Bolig, Have og Interiør","Gør-det-selv og Hobby","Bil, MC, Cykling og Båd","Sport og Fitness","Tøj og Accessories","Baby, Børn og Teenager","Computer og Elektronik","Telefoni og Internet","Musik og Film","Mad, Drikke og Fest","Sundhed og Personlig pleje","Outdoor, Natur og Dyr","Spil og Dating","Ferie og Oplevelser","Bøger og Kunst","Penge og Forsikring","Business-to-business","Shopping og Gaver","Erotik og Sex"]
CAT_SLUG = {c: s for c, s in zip(CATS, ["bolig-og-have","hobby-og-diy","bil-og-cykel","sport-og-fitness","toej-og-smykker","baby-og-boern","elektronik","telefoni","musik-og-film","mad-og-drikke","sundhed-og-skoenhed","dyr-og-outdoor","spil-og-dating","rejser-og-oplevelser","plakater-og-kunst","penge-og-forsikring","erhverv","gaver","erotik"])}
EXCLUDE = {"10702", "12729"}  # leadgen isolering + B2B SaaS passer ikke på en forbruger-rabatside

def short_name(n):
    n = re.split(r"\s+-\s+", n)[0]
    n = n.replace("Sportdres Fiskegrej.dk", "Fiskegrej.dk").replace(" ApS", "").replace(" DK", "").replace(" Dating", "")
    return n.strip()

def slugify(s):
    s = s.lower()
    for a, b in [("æ","ae"),("ø","oe"),("å","aa"),("ö","oe"),("ü","u"),("é","e"),("´",""),("&","og"),("!","")]:
        s = s.replace(a, b)
    s = re.sub(r"\.(dk|com|eu|nu|de)$", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s

def load():
    approved = dict(APPROVED)
    for l in open(os.path.join(ROOT, 'data/new_approved.txt'), encoding='utf-8'):
        if l.strip():
            pid, bid, host, desc = l.rstrip('\n').split('|', 3)
            approved[pid] = (bid, host, desc)
    stores = []
    for line in open(os.path.join(ROOT, 'data/programs_raw.txt'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        cat, pid, name, st, comm = line.strip().split('|')
        if pid in EXCLUDE:
            continue
        if pid not in approved:
            continue
        if st == 'A':
            continue
        bid, host, desc = approved[pid]
        sn = short_name(name)
        stores.append(dict(id=pid, name=sn, full_name=name, slug=slugify(sn), cat=CATS[int(cat)], cat_slug=CAT_SLUG[CATS[int(cat)]],
                           bid=bid, host=host, desc=desc, codes=CODES.get(pid, []),
                           link=f"https://www.partner-ads.com/dk/klikbanner.php?partnerid={PARTNER_ID}&bannerid={bid}"))
    return stores

if __name__ == '__main__':
    s = load()
    print(len(s), sum(1 for x in s if x['codes']))
    json.dump([{k: x[k] for k in ('slug','name','cat','host','desc','codes')} for x in s], open(os.path.join(ROOT, 'data/for_agents.json'),'w'), ensure_ascii=False, indent=1)
    print([x['slug'] for x in s])
