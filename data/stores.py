# -*- coding: utf-8 -*-
"""Kilde: Partner-ads (konto 29233), hentet 28.11.2026.
Kun programmer der TILLADER rabatkodesider (filter visprg=10).
approved=True  -> vises på sitet (affiliate-link via bannerid)
approved=False -> ansøgt/ikke ansøgt; aktiveres når godkendt (sæt bid + approved)
Koder: kun koder annoncøren selv har udsendt via Partner-ads. Udløbne koder er udeladt.
"""
PARTNER_ID = "29233"
UPDATED = "2026-12-01"

# id: (bannerid, host, beskrivelse fra annoncøren)
APPROVED = {
 "492": ("3252","www.batteribyen.dk","Batterier, ladere, elværktøj og havemaskiner til private og virksomheder."),
 "512": ("10494","fiskegrej.dk","Fiskegrej og outdoorprodukter i stort udvalg."),
 "2753": ("17770","www.billigepokaler.dk","Pokaler, medaljer, awards og statuetter med gravering – online siden 2007."),
 "4112": ("39174","www.dating.dk","Danmarks første datingsite, dansk ejet, med tusindvis af singler."),
 "4369": ("38484","www.denintelligentekrop.dk","Træningsudstyr til pilates, yoga, crossfit og sund krop."),
 "4571": ("37441","www.senior.dk","Dating for danskere over 50 år."),
 "4629": ("38301","www.nemmegaver.dk","Online gavebutik med gratis indpakning og kort. Gratis fragt ved køb over 500 kr."),
 "4935": ("60068","www.findforsikring.dk","Forsikringsportal: få 3 gratis tilbud på dine forsikringer."),
 "4949": ("42382","sokkeposten.dk","Strømper i alle størrelser og farver, bl.a. iZ sock i bambus og bomuld. Fri fragt."),
 "5072": ("44046","bytika.dk","Danskproducerede møbler i høj kvalitet, lavet efter kundens ønsker."),
 "5691": ("53363","www.raw58.dk","Rustikke tøjstativer, skoreoler og reoler i vandrør siden 2016."),
 "6404": ("72059","www.designhome.dk","Oxiderede kobberlamper, 3D-verdenskort, unikke lamper og møbler. E-mærket."),
 "7132": ("74171","www.homeshop.dk","Online byggemarked med alt til hus og have, grill og smart home."),
 "7146": ("67689","www.alensa.dk","Originale kontaktlinser og plejeprodukter fra autoriserede producenter."),
 "7425": ("70746","dinled.dk","LED-produkter til hjem, køretøjer, både, planter og erhverv."),
 "7505": ("71817","buump.com","Alt til graviditet, fødsel og barsel: ventetøj, ammetøj, hudpleje og gaver."),
 "7567": ("72889","www.legekammeraten.dk","Børnetøj og legetøj til enhver pengepung."),
 "7781": ("79755","freehandcoffeeclub.dk","Specialkaffe ristet på eget risteri, handlet direkte med bønder i Honduras."),
 "7812": ("75786","annebrauner.dk","Designersmykker af Anne Brauner – elegance og luksus som alle har råd til."),
 "7945": ("76974","www.daniabikes.com","Cykler, tilbehør, reservedele og cykelbeklædning med eget værksted."),
 "7947": ("95402","bubliq.com","Eksklusive danske sodavandsmaskiner og tilbehør med fokus på design."),
 "8093": ("77671","www.droneland.dk","Kvalitetsdroner, robotter og smart home-produkter."),
 "8351": ("81438","kispus.dk","Personlige stjernehimmel-plakater fra en særlig dato og et særligt sted."),
 "8636": ("84819","unikplakat.dk","Plakater med egne designs, printet i eget værksted."),
 "8791": ("86051","nordic-wellness.dk","Massageudstyr og personlig pleje i høj kvalitet."),
 "8851": ("87319","www.cbl-fitness.dk","Dansk webshop med træningsleggings, toppe og headsets."),
 "9411": ("93154","billigerobotknive.dk","Knive og reservedele til robotplæneklippere."),
 "9482": ("96256","ascendic.dk","Træningsmaskiner til hjemmet: reformers, motionscykler, løbebånd og romaskiner."),
 "9560": ("96690","heyo.dk","Rideudstyrsbutik i Sønderborg med pleje, tilskud og udstyr til rytter og hest."),
 "9912": ("97492","fishnote.dk","Kvalitetsfiskegrej, primært til put and take."),
 "10072": ("99173","www.travshoppen.dk","Trav- og rideudstyr fra bl.a. Premier Equine, LeMieux og Back on Track."),
 "10088": ("99434","www.aerislumen.com","Håndlavede lamper i kobber og messing – de originale Aeris Lumen-lamper."),
 "10090": ("100109","www.gebenna.com","Online farvehandel med maling og dekorative produkter i høj kvalitet."),
 "10098": ("105878","daily-living.dk","Kvalitetsmøbler og brugskunst til hjemmet til fornuftige priser."),
 "10254": ("105593","denlillerytter.dk","Rideudstyr til den lille rytter og ponyen. E-mærket."),
 "10552": ("104413","gammelholmslove.dk","Naturlige produkter: Cocoon-sengetøj, madrasser og dyner i kapok, uld og silke."),
 "10702": ("105348","www.danskisolering.dk","Efterisolering af loft og hulmur i huse opført før 1984."),
 "10740": ("106485","www.godebakterier.dk","Produkter til dyrs mave- og tarmsundhed."),
 "10778": ("105789","www.altikrea.dk","Krea-artikler og hobbymaterialer."),
 "10862": ("106589","wowpadel.dk","Padeludstyr fra Siux: bat, bolde, grips og kantbeskyttere."),
 "10939": ("106967","greenvibe.dk","Bæredygtige danske mærker: møbler, tøj, tekstiler og skønhed."),
 "10969": ("107327","blicherfuglsang.dk","Smykker designet på eget værksted af Malene og hendes døtre."),
 "10991": ("107470","plakatsnedkeren.dk","Naturplakater og undervandsplakater fra hele Danmark – egne fotos."),
 "11007": ("107551","hanevild.dk","Økologisk børnetøj i strik med håndbroderier."),
 "11043": ("108738","sikkerhedsgiganten.dk","Sikkerhedsudstyr, arbejdstøj og rengøring."),
 "11084": ("108320","jule-sweaters.dk","Julesweatere og julepyjamas i over 200 designs. Fri fragt fra 399 kr."),
 "11100": ("108257","dhwines.dk","Vin fra hverdagsfavoritter til eftertragtede flasker – kæmpe sortiment."),
 "11157": ("109345","www.skovhuus-strik.com","Højteknologisk strik til kvalitetsbevidste kvinder."),
 "11233": ("109273","sistieshop.dk","Dansk smykkevirksomhed med elegante, tidløse smykker."),
 "11238": ("109593","gainerlab.dk","Dansk grooming-brand med stylingprodukter til mænd."),
 "11254": ("112206","findelpriser.dk","Indhent op til 3 tilbud på el og find en billigere elaftale."),
 "11266": ("109952","kidskitchen.dk","Køkkentøj til børn, så de kan være sikkert med i køkkenet."),
 "11381": ("110708","bilbuster.dk","Trådløse håndstøvsugere til bilen, bl.a. Dustbuster 3.0."),
 "11497": ("111223","lextonlinks.dk","Dansk golftøj og tøj til sport og fritid siden 2017."),
 "11505": ("111320","guldsmedlind.dk","Egne smykker og luksussmykker fra danske designere."),
 "11508": ("112613","beerpongshoppen.dk","Beerpong-kopper, beerpong-borde og ølbonger."),
 "11588": ("112144","www.snowdays.dk","Skibutik: ski, støvler, briller, skitøj, hjelme fra Rossignol, K2, Hestra m.fl."),
 "11590": ("111948","probrush.dk","Hårredskaber som multistyler og varmebørste."),
 "11619": ("112122","www.smartscan.dk","Kropsscanner-badevægt med fedtprocent, muskelmasse og 27 andre målinger."),
 "11656": ("112371","housezone.dk","Snedkerlavede designelementer, affaldssortering og lamper til køkken og bad."),
 "11712": ("112663","mammu.dk","Miljøvenlige madkasser og drikkedunke med gravering."),
 "11724": ("113118","neuthox.dk","Rengøringskits til vandtanke i campingvogne, autocampere og både."),
 "11770": ("113179","tumler.dk","Motoriklegetøj til børn i nordisk design."),
 "11832": ("113531","beadhouse.dk","Københavns perleunivers siden 1979: perler, smykker og DIY-materialer."),
 "11967": ("113494","bodyflex.dk","Premium pilates reformers til hjemmetræning."),
 "12003": ("113495","screenbooster.dk","Ekstra skærme til laptops, bl.a. dobbeltskærmen Horizon."),
 "12014": ("113490","roboshine.dk","Elektriske vinduespudsere."),
 "12042": ("113664","hydrolife.dk","Antioxidantrige sundhedsprodukter, bl.a. HydroBottle Pro."),
 "12729": ("118069","prislogik.dk","Automatisk prisovervågning af webshop-konkurrenter (B2B)."),
}

# Koder/tilbud. key = program-id. expires: ISO-dato eller None (løbende)
# kind: "code" | "deal"
CODES = {
 # ---- GODKENDTE ----
 "10088": [dict(kind="code", code="aerislumen10%", value="10%", title="10% rabat på alle lamper", terms="Gælder alle produkter. Kan ikke bruges sammen med andre rabatkoder.", expires=None)],
 "11832": [dict(kind="code", code="velkommen1", value="10%", title="10% rabat hos Beadhouse", terms="", expires=None)],
 "11508": [dict(kind="code", code="beerpong5", value="Rabat", title="Rabatkode til Beerpongshoppen", terms="Rabatkoden er udleveret af Beerpongshoppen. Se rabatten i kurven.", expires=None)],
 "7947": [dict(kind="code", code="bubliq15", value="15%", title="15% rabat på udvalgte varer", terms="Gælder udvalgte varer. Tidsubegrænset. Kan ikke kombineres med andre tilbud eller rabatter.", expires=None)],
 "7945": [dict(kind="code", code="partner", value="Outlet", title="Ekstra rabat på udvalgte outletvarer", terms="Gælder udvalgte outletvarer.", expires=None)],
 "6404": [
   dict(kind="code", code="kobberlampe10%", value="10%", title="10% rabat på kobberlamper", terms="Gælder kategorien kobberlamper. Kan ikke bruges sammen med andre rabatkoder.", expires=None),
   dict(kind="code", code="vintage", value="10%", title="10% rabat på vintage møbler", terms="Gælder kategorien vintage møbler. Kan ikke bruges sammen med andre rabatkoder.", expires=None),
   dict(kind="code", code="gratisfragt", value="Fri fragt", title="Gratis fragt", terms="Kan ikke bruges sammen med andre rabatkoder.", expires=None)],
 "11100": [
   dict(kind="code", code="PA10024", value="100 kr.", title="100 kr. rabat på hele shoppen", terms="", expires=None),
   dict(kind="code", code="PA524", value="5%", title="5% rabat på hele shoppen", terms="", expires=None)],
 "8093": [dict(kind="code", code="Velkommen", value="Rabat", title="Velkomstrabat ved køb over 750 kr.", terms="Virker ved køb over 750 kr. Løbende kode.", expires=None)],
 "7781": [
   dict(kind="code", code="freehand15", value="15%", title="15% rabat på kaffe", terms="Gælder ikke nedsatte produkter.", expires=None),
   dict(kind="code", code="fcc10", value="10%", title="10% rabat på kaffe", terms="Gælder ikke nedsatte produkter.", expires=None)],
 "10939": [dict(kind="code", code="Welcome15", value="15%", title="15% rabat på første ordre", terms="Gælder kundens første ordre.", expires=None)],
 "12042": [
   dict(kind="code", code="HydrolifeBlackWeeks10", value="10%", title="Black Weeks: 10% ekstra rabat", terms="Black Weeks-kampagne. HydroBottle Pro er samtidig sat ned fra 1.599 kr. til 899 kr.", expires="2026-11-29"),
   dict(kind="code", code="Sundhed5", value="5%", title="5% rabat på hele ordren", terms="", expires=None)],
 "11266": [dict(kind="code", code="NYKUNDE10", value="10%", title="10% rabat til nye kunder", terms="", expires=None)],
 "8351": [dict(kind="code", code="stjernestøv", value="10%", title="10% rabat på alle stjernekort", terms="Gælder alle varer. Ingen slutdato.", expires=None)],
 "11590": [dict(kind="code", code="PROBRUSH5X", value="Rabat", title="Rabatkode til Probrush", terms="Rabatkoden er udleveret af Probrush. Se rabatten i kurven.", expires=None)],
 "5691": [dict(kind="code", code="FRIFRAGT58", value="Fri fragt", title="Fri fragt ved køb over 249 kr.", terms="Kan ikke kombineres med andre rabatkoder.", expires=None)],
 "11619": [dict(kind="code", code="SUND5", value="Rabat", title="Rabatkode til Smartscan", terms="Rabatkoden er udleveret af Smartscan. Se rabatten i kurven.", expires=None)],
 "10862": [dict(kind="code", code="wow20", value="20%", title="20% rabat på alt padeludstyr", terms="Gælder alt undtagen outlet-sektionen.", expires="2026-12-31")],
 "9482": [dict(kind="code", code="ReformerPartner", value="12%", title="12% rabat på reformers", terms="Gælder reformers.", expires=None)],
 "4629": [dict(kind="deal", code="", value="Fri fragt", title="Gratis fragt ved køb over 500 kr.", terms="Gratis gaveindpakning og kort følger med.", expires=None)],
 "4949": [dict(kind="deal", code="", value="Fri fragt", title="Fri fragt på hele shoppen", terms="", expires=None)],
 "11084": [dict(kind="deal", code="", value="Fri fragt", title="Fri fragt fra 399 kr.", terms="Dag-til-dag-levering.", expires=None)],
 "4935": [dict(kind="deal", code="", value="Gratis", title="Få 3 gratis forsikringstilbud", terms="Uforpligtende sammenligning.", expires=None)],
 "11254": [dict(kind="deal", code="", value="Gratis", title="Få op til 3 gratis eltilbud", terms="Uforpligtende.", expires=None)],
 # ---- AFVENTER GODKENDELSE (vises først når approved) ----
 "12706": [dict(kind="code", code="VELKOMST50", value="50 kr.", title="50 kr. ekstra oveni Black Month", terms="1 gang pr. kunde. Oveni Black Month-tilbud på 200 kr.", expires="2026-11-30"), dict(kind="code", code="VELKOMMEN10", value="10%", title="10% på første køb", terms="", expires="2027-04-16")],
 "12525": [dict(kind="code", code="UDENBORING10", value="10%", title="10% på første ordre", terms="", expires=None), dict(kind="code", code="FRIFRAGT26", value="Fri fragt", title="Fri fragt til pakkeshop", terms="", expires=None)],
 "12857": [dict(kind="code", code="Happy10", value="10%", title="10% rabat", terms="", expires=None)],
 "12218": [dict(kind="code", code="RENGØRING007", value="10%", title="10% på hele ordren", terms="", expires=None)],
 "12827": [dict(kind="code", code="10RABAT", value="10%", title="10% rabat", terms="", expires=None)],
 "7643": [dict(kind="code", code="PA-10-4UGDCG7C", value="10%", title="10% på bambus-rullegardiner", terms="", expires=None)],
 "5918": [dict(kind="code", code="QH96R5XKDJEE", value="10%", title="10% på udvalgte kollektioner", terms="Min. køb 300 kr. Ikke nedsatte varer.", expires=None)],
 "10610": [dict(kind="code", code="Matrivo25", value="5%", title="5% kunderabat", terms="", expires=None)],
 "9247": [dict(kind="code", code="2024rabat10", value="10%", title="10% på hele sortimentet", terms="Ikke udsalg. 1 gang pr. kunde.", expires="2027-12-31")],
 "11487": [dict(kind="code", code="Gratisfragt", value="Fri fragt", title="Gratis fragt", terms="", expires=None)],
 "12391": [dict(kind="code", code="Sprout10", value="10%", title="10% på hele shoppen", terms="", expires=None)],
 "12833": [dict(kind="code", code="PLASTIKFRI26", value="20%", title="20% rabat", terms="", expires="2026-12-31")],
 "10099": [dict(kind="code", code="Skærebrætter1126", value="50%", title="50% på skærebrætter", terms="Gælder kategorien skærebrætter.", expires="2026-11-29")],
 "12796": [dict(kind="code", code="BLACK", value="15%", title="Black Friday Week: 15%", terms="", expires="2026-11-29"), dict(kind="code", code="CYBER", value="15%", title="Cyber Monday: 15%", terms="Gælder 30. november.", expires="2026-11-30")],
 "11704": [dict(kind="code", code="MYSPORTS10", value="10%", title="10% på hele ordren", terms="1 gang pr. kunde.", expires=None)],
 "11630": [dict(kind="code", code="Goldi25", value="25%", title="25% ekstra på første ordre", terms="", expires=None)],
 "2514": [dict(kind="code", code="ads10", value="10%", title="10% rabat", terms="", expires=None)],
 "8696": [dict(kind="code", code="SPAR20", value="20%", title="20% på hele webshoppen", terms="", expires=None)],
 "8826": [dict(kind="code", code="1210", value="10%", title="10% rabat", terms="", expires=None)],
 "12210": [dict(kind="code", code="VIP15", value="15%", title="15% rabat", terms="", expires=None)],
 "11932": [dict(kind="code", code="spar10nu", value="10%", title="10% rabat", terms="", expires=None)],
 "10762": [dict(kind="code", code="Affiliate_PA", value="10%", title="10% rabat", terms="", expires=None)],
 "12885": [dict(kind="code", code="VELKOMMEN10", value="10%", title="10% til nye kunder", terms="Ved første køb over 500 kr.", expires=None)],
 "12321": [dict(kind="code", code="CUDDLE15", value="15%", title="15% rabat", terms="", expires=None)],
 "10060": [dict(kind="code", code="Spar10", value="10%", title="10% rabat", terms="", expires=None)],
 "12501": [dict(kind="code", code="GAVE15", value="15%", title="15% på hele shoppen", terms="", expires="2026-12-24"), dict(kind="code", code="SKAERMFRI10", value="10%", title="10% på hele shoppen", terms="", expires="2026-12-31")],
 "9650": [dict(kind="code", code="MLN10", value="10%", title="10% på alle produkter", terms="", expires=None)],
 "12420": [dict(kind="code", code="SCREENFREE10", value="10%", title="10% på hele ordren", terms="", expires=None)],
 "12223": [dict(kind="code", code="Retro5", value="5%", title="5% rabat", terms="", expires=None)],
 "10136": [dict(kind="code", code="Velkommen", value="40 kr.", title="40 kr. ved køb over 750 kr.", terms="", expires=None)],
 "12705": [dict(kind="code", code="VELKOMMEN10", value="10%", title="10% til nye kunder", terms="", expires=None)],
 "11856": [dict(kind="code", code="10NGE2FTXY", value="10%", title="10% på ikke nedsatte varer", terms="", expires=None)],
 "12583": [dict(kind="code", code="køkken10", value="10%", title="10% rabat", terms="", expires=None)],
 "12782": [dict(kind="code", code="Velkommen2026", value="15%", title="15% rabat", terms="", expires=None)],
 "11322": [dict(kind="code", code="POWDER10", value="10%", title="10% på alle produkter", terms="", expires=None)],
 "12659": [dict(kind="code", code="DANES15", value="15%", title="15% på hele shoppen", terms="", expires=None)],
 "12674": [dict(kind="code", code="Deepbalance10", value="10%", title="10% rabat", terms="", expires=None)],
 "12137": [dict(kind="code", code="Funchis-p10", value="10%", title="10% på alle produkter", terms="", expires=None)],
 "12105": [dict(kind="code", code="Welcome10", value="10%", title="10% rabat", terms="", expires=None)],
 "11908": [dict(kind="code", code="Hugge5", value="5%", title="5% ekstra rabat", terms="", expires=None)],
 "11682": [dict(kind="code", code="ionic5", value="5%", title="5% på hele ordren", terms="", expires=None)],
 "12274": [dict(kind="code", code="VELKOMMEN10", value="10%", title="10% rabat", terms="", expires=None)],
 "12337": [dict(kind="code", code="REST10", value="10%", title="10% rabat", terms="", expires=None)],
 "10786": [dict(kind="code", code="TRYSKNS", value="10%", title="10% på første ordre", terms="", expires=None)],
 "8778": [dict(kind="code", code="SOVBEDRE", value="10%", title="10% rabat", terms="", expires=None)],
 "11476": [dict(kind="code", code="VELKOMMEN100", value="100 kr.", title="100 kr. ved første køb", terms="", expires=None)],
 "12442": [dict(kind="code", code="Amazing10", value="10%", title="10% på hele ordren", terms="", expires=None)],
 "12573": [dict(kind="code", code="BlackWeek26", value="15%", title="Black Week: 15% på alt", terms="Ved køb for mindst 50 kr.", expires="2026-11-30")],
 "9349": [dict(kind="code", code="eb22Xaff", value="10%", title="10% på alt", terms="", expires=None)],
 "7003": [dict(kind="code", code="rabat10", value="10%", title="10% rabat", terms="", expires=None)],
 "9875": [dict(kind="code", code="Givmig2", value="2%", title="2% rabat", terms="", expires=None)],
}

# ---- Tilføjet 29.11.2026: flere koder og tilbud fra annoncørernes program-info i Partner-ads ----
def _add(pid, **kw):
    kw.setdefault("terms", ""); kw.setdefault("expires", None); kw.setdefault("code", "")
    CODES.setdefault(pid, []).append(kw)

_add("8033", kind="code", code="F9XJ6MRY", value="10%", title="10% rabat på udvalgte brands", terms="Gælder Celestials, Bound, Pleaser, Mr. Dixon, Sustain og Lovelii. Kan ikke kombineres med andre koder.")
_add("8033", kind="code", code="875WTSW4", value="Gave", title="Gratis glidecreme med i købet", terms="Produktet tilføjes automatisk, når koden bruges. Kan ikke kombineres med andre koder.")
_add("8033", kind="code", code="SR5CCU7B", value="Gave", title="Gratis pakke kondomer med i købet", terms="Produktet tilføjes automatisk, når koden bruges. Kan ikke kombineres med andre koder.")
_add("11704", kind="code", code="FRIFRAGT48", value="Fri fragt", title="Fri fragt til pakkeshop", terms="1 gang pr. kunde. Gælder kun levering til pakkeshop.")
_add("12102", kind="code", code="juli", value="15%", title="15% rabat hos PawFix")
_add("10060", kind="deal", value="3 for 2", title="Tag 3, betal for 2", terms="Tilbuddet er oplyst af Djævlehuen.")
_add("11666", kind="deal", value="15-20%", title="15% ved mere end to sæt, 20% ved mere end fem", terms="Rabatten trækkes automatisk fra i kurven.")
_add("12446", kind="deal", value="10%", title="10% rabat ved tilmelding til nyhedsbrev")
_add("10901", kind="deal", value="10%", title="10% rabatkode ved tilmelding til nyhedsbrev", terms="Butikken har også pakketilbud, bl.a. 2 grydeorganizere for 599 kr.")
_add("12977", kind="deal", value="15%", title="15% på din første GoBlender via nyhedsbrevet", terms="Tilmeld dig nyhedsbrevet på goblend.dk for at få rabatten.")
_add("11199", kind="deal", value="15%", title="15% rabat ved tilmelding til nyhedsbrev", terms="Rabatkoden sendes ved tilmelding.")
_add("9952", kind="deal", value="10%", title="10% rabat som medlem af Songshape Family")
_add("12642", kind="deal", value="5%", title="5% rabat ved tilmelding til nyhedsbrev")
_add("10144", kind="deal", value="2%", title="2% loyalitetsrabat på alle køb", terms="10% loyalitetsrabat på stop madspild-programmet.")
_add("12260", kind="deal", value="Deal", title="Ny ugens deal hver mandag")
_add("11630", kind="deal", value="Fri fragt", title="Gratis fragt og gratis retur")
_add("12601", kind="deal", value="Fri fragt", title="Fri fragt ved køb over 499 kr.")

# ---- Tilføjet 30.11.2026 ----
_add("11081", kind="deal", value="3 for 2", title="3 smykker til 2's pris", terms="Rabatten trækkes automatisk fra ved kassen.")
_add("8860", kind="deal", value="Fri fragt", title="Gratis fragt ved køb over 798 kr.")
_add("12861", kind="deal", value="Fri fragt", title="Fri fragt og 365 nætters søvngaranti")
