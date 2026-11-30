import os, random, html
random.seed(42)
OUT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(OUT, "images", "demo")
os.makedirs(IMG, exist_ok=True)

catalogs = {
    "Dori vositalari": {
        "Og'riq qoldiruvchilar": [
            ("Paracetamol 500 mg", "Farmak", 12000, "Isitma va og'riqni pasaytiradi. Kattalar uchun kuniga 3-4 marta 1 tabletka.", 0, "tablet"),
            ("Ibuprofen 400 mg", "Berlin-Chemie", 18500, "Yallig'lanishga qarshi va og'riq qoldiruvchi vosita.", 0, "tablet"),
            ("Nurofen Forte", "Reckitt", 42000, "Bosh, tish va mushak og'riqlarida tez ta'sir qiladi.", 0, "tablet"),
            ("Ketonal 100 mg", "Sandoz", 35000, "Kuchli og'riqlarda qo'llaniladigan kapsulalar.", 1, "capsule"),
            ("Spazmalgon", "Sopharma", 21000, "Spazm va og'riqni bartaraf etadi.", 0, "tablet"),
        ],
        "Shamollash va gripp": [
            ("Teraflu limonli", "GSK", 48000, "Gripp va shamollash belgilarini yengillashtiruvchi kukun.", 0, "sachet"),
            ("Coldrex MaxGrip", "Perrigo", 52000, "Isitma, burun bitishi va bosh og'rig'iga qarshi.", 0, "sachet"),
            ("Arbidol 100 mg", "Pharmstandard", 67000, "Virusga qarshi kapsulalar.", 0, "capsule"),
            ("Ingavirin 90 mg", "Valenta", 89000, "Gripp va O'RVIni davolash uchun.", 0, "capsule"),
            ("Strepsils", "Reckitt", 29000, "Tomoq og'rig'iga qarshi so'riladigan pastilkalar.", 0, "box"),
        ],
        "Antibiotiklar": [
            ("Amoksiklav 625 mg", "Sandoz", 78000, "Keng ta'sir doirasidagi antibiotik. Faqat retsept bilan.", 1, "tablet"),
            ("Azitromitsin 500 mg", "Pharmstandard", 46000, "Nafas yo'llari infeksiyalarida qo'llaniladi.", 1, "capsule"),
            ("Tsiprofloksatsin 500 mg", "KRKA", 31000, "Bakterial infeksiyalarga qarshi.", 1, "tablet"),
            ("Sefiksim 400 mg", "Nobel", 95000, "Sefalosporinlar guruhiga mansub antibiotik.", 1, "capsule"),
        ],
        "Yurak va qon bosimi": [
            ("Lizinopril 10 mg", "Gedeon Richter", 27000, "Qon bosimini pasaytiradi.", 1, "tablet"),
            ("Amlodipin 5 mg", "KRKA", 19000, "Gipertoniya va stenokardiyada.", 1, "tablet"),
            ("Kardiomagnil 75 mg", "Takeda", 38000, "Qon quyqalari hosil bo'lishining oldini oladi.", 0, "tablet"),
            ("Validol", "Farmak", 6500, "Yurak sohasidagi noxushlikda til ostiga.", 0, "tablet"),
        ],
        "Oshqozon-ichak": [
            ("Omeprazol 20 mg", "Nobel", 16000, "Oshqozon kislotaligini kamaytiradi.", 0, "capsule"),
            ("Mezim Forte", "Berlin-Chemie", 33000, "Ovqat hazm qilishni yaxshilovchi fermentlar.", 0, "tablet"),
            ("Smekta", "Ipsen", 41000, "Diareyada qo'llaniladigan kukun.", 0, "sachet"),
            ("Linex", "Sandoz", 72000, "Ichak mikroflorasini tiklaydi.", 0, "capsule"),
        ],
    },
    "Vitaminlar va BAD": {
        "Vitaminlar": [
            ("Vitamin C 1000 mg", "Solgar", 85000, "Immunitetni mustahkamlaydi. Kuniga 1 tabletka.", 0, "bottle"),
            ("Vitamin D3 2000 IU", "Now Foods", 110000, "Suyak va immunitet uchun.", 0, "bottle"),
            ("Supradin", "Bayer", 98000, "Multivitamin va minerallar kompleksi.", 0, "box"),
            ("Aevit", "Mirrolla", 14000, "A va E vitaminlari kapsulalarda.", 0, "capsule"),
        ],
        "Minerallar": [
            ("Magne B6", "Sanofi", 64000, "Magniy va B6 vitamini, charchoq va stressda.", 0, "tablet"),
            ("Kalsiy D3 Nikomed", "Takeda", 58000, "Kalsiy va D3 vitamini.", 0, "bottle"),
            ("Omega-3", "Solgar", 135000, "Baliq yog'i, yurak va miya salomatligi uchun.", 0, "bottle"),
        ],
    },
    "Gigiyena va parvarish": {
        "Teri parvarishi": [
            ("Bepanten krem", "Bayer", 56000, "Teri qurishi va yoriqlarida.", 0, "tube"),
            ("Pantenol sprey", "Ratiopharm", 47000, "Kuyish va teri shikastlanishida.", 0, "bottle"),
            ("Levomekol malham", "Nizhfarm", 15000, "Yaralarni davolovchi malham.", 0, "tube"),
        ],
        "Og'iz gigiyenasi": [
            ("Lacalut Active", "Dr. Theiss", 32000, "Milklarni mustahkamlovchi tish pastasi.", 0, "tube"),
            ("Listerine 250 ml", "Johnson & Johnson", 39000, "Og'iz chayqash uchun suyuqlik.", 0, "bottle"),
        ],
    },
    "Tibbiy buyumlar": {
        "Tibbiy asboblar": [
            ("Omron M2 tonometr", "Omron", 520000, "Avtomatik qon bosimini o'lchagich.", 0, "device"),
            ("Raqamli termometr", "Microlife", 45000, "Tez va aniq harorat o'lchash.", 0, "device"),
            ("Pulsoksimetr", "Armed", 180000, "Qondagi kislorod va pulsni o'lchaydi.", 0, "device"),
        ],
        "Bog'lov materiallari": [
            ("Steril bint 7x14", "Lekko", 5000, "Steril dokali bint.", 0, "box"),
            ("Leykoplastir to'plami", "Hansaplast", 22000, "Turli o'lchamdagi plastirlar.", 0, "box"),
            ("Tibbiy niqob (50 dona)", "MedPoint", 25000, "Uch qavatli bir martalik niqoblar.", 0, "box"),
        ],
    },
}

from en_data import catalogs
palette = ["#0ea5e9", "#10b981", "#6366f1", "#f43f5e", "#f59e0b", "#14b8a6", "#8b5cf6", "#ec4899", "#22c55e", "#3b82f6"]

def shape(kind, c):
    if kind in ("tablet",):
        return f'<rect x="90" y="110" width="220" height="150" rx="16" fill="#fff" stroke="{c}" stroke-width="4"/>' + "".join(
            f'<circle cx="{130+i*47}" cy="{150+j*70}" r="18" fill="{c}" opacity=".85"/>' for i in range(4) for j in range(2))
    if kind == "capsule":
        return "".join(f'<g transform="rotate({-30+i*30} 200 190)"><rect x="140" y="{165}" width="120" height="44" rx="22" fill="{c}"/><rect x="200" y="165" width="60" height="44" rx="22" fill="#fff" stroke="{c}" stroke-width="3"/></g>' for i in range(3))
    if kind == "bottle":
        return f'<rect x="160" y="80" width="80" height="30" rx="6" fill="#334155"/><rect x="140" y="105" width="120" height="170" rx="20" fill="{c}"/><rect x="150" y="150" width="100" height="70" rx="8" fill="#fff"/><text x="200" y="193" text-anchor="middle" font-size="22" font-weight="700" fill="{c}">Rx</text>'
    if kind == "tube":
        return f'<polygon points="120,120 280,120 260,260 140,260" fill="{c}"/><rect x="175" y="260" width="50" height="30" rx="5" fill="#334155"/><rect x="140" y="160" width="120" height="50" rx="6" fill="#fff" opacity=".9"/>'
    if kind == "sachet":
        return "".join(f'<rect x="{100+i*40}" y="{100+i*15}" width="150" height="160" rx="10" fill="{c}" opacity="{.5+i*.25}" stroke="#fff" stroke-width="3"/>' for i in range(3))
    if kind == "device":
        return f'<rect x="120" y="90" width="160" height="190" rx="22" fill="#fff" stroke="{c}" stroke-width="5"/><rect x="140" y="115" width="120" height="70" rx="8" fill="#0f172a"/><text x="200" y="163" text-anchor="middle" font-size="34" font-family="monospace" fill="#22d3ee">120</text><circle cx="200" cy="235" r="24" fill="{c}"/>'
    return f'<rect x="110" y="100" width="180" height="170" rx="12" fill="{c}"/><rect x="110" y="100" width="180" height="40" rx="12" fill="#fff" opacity=".35"/><path d="M190 175h20v20h20v20h-20v20h-20v-20h-20v-20h20z" fill="#fff"/>'

def esc(s): return html.escape(s, quote=True)

def med_svg(name, producer, kind, c):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 400 400">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}" stop-opacity=".12"/><stop offset="1" stop-color="{c}" stop-opacity=".28"/></linearGradient></defs>
<rect width="400" height="400" fill="url(#g)"/>
{shape(kind, c)}
<text x="200" y="330" text-anchor="middle" font-family="Arial, sans-serif" font-size="{24 if len(name)<=22 else max(15, int(24*22/len(name)))}" font-weight="700" fill="#0f172a">{esc(name)}</text>
<text x="200" y="360" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" fill="#475569">{esc(producer)}</text>
</svg>'''

def banner_svg(title, sub, c1, c2):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="560" viewBox="0 0 1400 560">
<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>
<rect width="1400" height="560" fill="url(#b)"/>
<circle cx="1150" cy="140" r="220" fill="#fff" opacity=".08"/><circle cx="1250" cy="460" r="160" fill="#fff" opacity=".1"/>
<path d="M1060 220h60v60h60v60h-60v60h-60v-60h-60v-60h60z" fill="#fff" opacity=".9"/>
<text x="90" y="250" font-family="Arial, sans-serif" font-size="68" font-weight="800" fill="#fff">{esc(title)}</text>
<text x="90" y="320" font-family="Arial, sans-serif" font-size="32" fill="#fff" opacity=".9">{esc(sub)}</text>
<rect x="90" y="370" width="260" height="64" rx="32" fill="#fff"/><text x="220" y="412" text-anchor="middle" font-family="Arial, sans-serif" font-size="26" font-weight="700" fill="{c1}">Xarid qilish</text>
</svg>'''

def q(s): return "'" + s.replace("'", "''") + "'"

sql = ["BEGIN;"]
sql.append('TRUNCATE "Payments","OrderDetails","Orders","CartItems","Favorites","Banners","Medications","Categories","Catalogs" RESTART IDENTITY CASCADE;')
cat_ids = {}
med_rows = []
ci = 0; ki = 0; mi = 0
for cname, cats in catalogs.items():
    ci += 1
    sql.append(f'INSERT INTO "Catalogs"("Id","CatalogName","CreatedAt","UpdatedAt") OVERRIDING SYSTEM VALUE VALUES ({ci},{q(cname)},now(),now());')
    for kname, meds in cats.items():
        ki += 1
        cat_ids[kname] = ki
        sql.append(f'INSERT INTO "Categories"("Id","CategoryName","CatalogId","CreatedAt","UpdatedAt") OVERRIDING SYSTEM VALUE VALUES ({ki},{q(kname)},{ci},now(),now());')
        for (name, prod, price, desc, rx, kind) in meds:
            mi += 1
            c = palette[mi % len(palette)]
            fn = f"med-{mi:02d}.svg"
            open(os.path.join(IMG, fn), "w").write(med_svg(name, prod, kind, c))
            qty = random.choice([0, 5, 12, 25, 40, 60, 100, 150]) if mi % 9 == 0 else random.choice([8, 15, 25, 40, 60, 100, 150])
            status = 2 if qty == 0 else 1
            exp_days = random.randint(180, 900)
            created_days = random.randint(0, 60)
            med_rows.append((mi, price))
            sql.append(f'INSERT INTO "Medications"("Id","MedicationName","Description","Quantity","Price","Producer","ImageUrl","CategoryId","ExpiryDate","Status","Type","CreatedAt","UpdatedAt") OVERRIDING SYSTEM VALUE VALUES ({mi},{q(name)},{q(desc)},{qty},{price},{q(prod)},{q("/images/demo/"+fn)},{ki},now()+interval \'{exp_days} days\',{status},{rx},now()-interval \'{created_days} days\',now()-interval \'{created_days} days\');')

banners = [
    ("Shamollashga qarshi", "Gripp mavsumiga tayyormisiz? Barcha dorilar bir joyda", "#0284c7", "#22d3ee", "Shamollash va gripp", None),
    ("Vitaminlar -15%", "Immunitetingizni qishga tayyorlang", "#059669", "#a3e635", "Vitaminlar", None),
    ("Uyda sog'liq nazorati", "Tonometr va termometrlar yetkazib berish bilan", "#7c3aed", "#f472b6", "Tibbiy asboblar", None),
]
from en_data import banners
for i, (t, s, c1, c2, kname, _) in enumerate(banners, 1):
    fn = f"banner-{i}.svg"
    sql.append(f'INSERT INTO "Banners"("Id","Title","Description","ImageUrl","CategoryId","MedicationId","CreatedAt","UpdatedAt") OVERRIDING SYSTEM VALUE VALUES ({i},{q(t)},{q(s)},{q("/images/demo/"+fn)},{cat_ids[kname]},NULL,now(),now());')

# favorites, carts, orders for customers (user ids filled by shell: customers are all non-admin users)
sql.append("""
DO $$
DECLARE u record; o int; m int; n int; tot numeric; d timestamptz; methods text[] := ARRAY['Click','Payme','Cash'];
BEGIN
  PERFORM setseed(0.42);
  FOR u IN SELECT "Id" FROM "Users" WHERE "Status" = 2 LOOP
    INSERT INTO "Favorites"("UserId","MedicationId","CreatedAt","UpdatedAt")
      SELECT u."Id", x, now(), now() FROM (SELECT "Id" x FROM "Medications" ORDER BY random() LIMIT 3 + floor(random()*5)::int) s;
    INSERT INTO "CartItems"("UserId","MedicationId","Count","CreatedAt","UpdatedAt")
      SELECT u."Id", x, 1 + floor(random()*3)::int, now(), now() FROM (SELECT "Id" x FROM "Medications" WHERE "Quantity" > 0 ORDER BY random() LIMIT floor(random()*3)::int) s;
    FOR n IN 1..(1 + floor(random()*3)::int) LOOP
      d := now() - (floor(random()*45) || ' days')::interval - (floor(random()*600) || ' minutes')::interval;
      INSERT INTO "Orders"("OrderDate","IsCanceled","UserId","CreatedAt","UpdatedAt") VALUES (d, random() < 0.15, u."Id", d, d) RETURNING "Id" INTO o;
      INSERT INTO "OrderDetails"("Quantity","Price","Discount","MedicationId","OrderId","CreatedAt","UpdatedAt")
        SELECT 1 + floor(random()*3)::int, "Price", 0, "Id", o, d, d FROM (SELECT * FROM "Medications" ORDER BY random() LIMIT 1 + floor(random()*4)::int) s;
      SELECT sum("Quantity"*"Price") INTO tot FROM "OrderDetails" WHERE "OrderId" = o;
      INSERT INTO "Payments"("Amount","Status","PaymentDate","PaymentMethod","OrderId","CreatedAt","UpdatedAt")
        SELECT tot, CASE WHEN "IsCanceled" THEN 3 ELSE 1 END, d, methods[1 + floor(random()*3)::int], o, d, d FROM "Orders" WHERE "Id" = o;
    END LOOP;
  END LOOP;
END $$;
""")
for t in ["Catalogs", "Categories", "Medications", "Banners"]:
    sql.append(f'SELECT setval(pg_get_serial_sequence(\'"{t}"\',\'Id\'), (SELECT max("Id") FROM "{t}"));')
sql.append("COMMIT;")
open(os.path.join(OUT, "seed.sql"), "w").write("\n".join(sql))
print(mi, "medications,", ki, "categories,", ci, "catalogs")
