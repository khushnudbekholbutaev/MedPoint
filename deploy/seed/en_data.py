catalogs = {
    "Medicines": {
        "Pain relief": [
            ("Paracetamol 500 mg", "Farmak", 12000, "Reduces fever and pain. Adults: 1 tablet 3-4 times a day.", 0, "tablet"),
            ("Ibuprofen 400 mg", "Berlin-Chemie", 18500, "Anti-inflammatory pain reliever.", 0, "tablet"),
            ("Nurofen Forte", "Reckitt", 42000, "Fast relief for headache, toothache and muscle pain.", 0, "tablet"),
            ("Ketonal 100 mg", "Sandoz", 35000, "Capsules for strong pain.", 1, "capsule"),
            ("Spazmalgon", "Sopharma", 21000, "Relieves spasms and pain.", 0, "tablet"),
        ],
        "Cold and flu": [
            ("Theraflu Lemon", "GSK", 48000, "Powder that eases cold and flu symptoms.", 0, "sachet"),
            ("Coldrex MaxGrip", "Perrigo", 52000, "For fever, blocked nose and headache.", 0, "sachet"),
            ("Arbidol 100 mg", "Pharmstandard", 67000, "Antiviral capsules.", 0, "capsule"),
            ("Ingavirin 90 mg", "Valenta", 89000, "Treatment of flu and respiratory viral infections.", 0, "capsule"),
            ("Strepsils", "Reckitt", 29000, "Lozenges for sore throat.", 0, "box"),
        ],
        "Antibiotics": [
            ("Amoxiclav 625 mg", "Sandoz", 78000, "Broad-spectrum antibiotic. Prescription only.", 1, "tablet"),
            ("Azithromycin 500 mg", "Pharmstandard", 46000, "Used for respiratory tract infections.", 1, "capsule"),
            ("Ciprofloxacin 500 mg", "KRKA", 31000, "Treats bacterial infections.", 1, "tablet"),
            ("Cefixime 400 mg", "Nobel", 95000, "Cephalosporin antibiotic.", 1, "capsule"),
        ],
        "Heart and blood pressure": [
            ("Lisinopril 10 mg", "Gedeon Richter", 27000, "Lowers blood pressure.", 1, "tablet"),
            ("Amlodipine 5 mg", "KRKA", 19000, "For hypertension and angina.", 1, "tablet"),
            ("Cardiomagnyl 75 mg", "Takeda", 38000, "Helps prevent blood clots.", 0, "tablet"),
            ("Validol", "Farmak", 6500, "Placed under the tongue for heart discomfort.", 0, "tablet"),
        ],
        "Digestive health": [
            ("Omeprazole 20 mg", "Nobel", 16000, "Reduces stomach acid.", 0, "capsule"),
            ("Mezym Forte", "Berlin-Chemie", 33000, "Digestive enzymes.", 0, "tablet"),
            ("Smecta", "Ipsen", 41000, "Powder for diarrhea.", 0, "sachet"),
            ("Linex", "Sandoz", 72000, "Restores healthy gut flora.", 0, "capsule"),
        ],
    },
    "Vitamins and supplements": {
        "Vitamins": [
            ("Vitamin C 1000 mg", "Solgar", 85000, "Supports the immune system. 1 tablet a day.", 0, "bottle"),
            ("Vitamin D3 2000 IU", "Now Foods", 110000, "For bones and immunity.", 0, "bottle"),
            ("Supradyn", "Bayer", 98000, "Multivitamin and mineral complex.", 0, "box"),
            ("Aevit", "Mirrolla", 14000, "Vitamins A and E in capsules.", 0, "capsule"),
        ],
        "Minerals": [
            ("Magne B6", "Sanofi", 64000, "Magnesium and vitamin B6 for fatigue and stress.", 0, "tablet"),
            ("Calcium D3 Nycomed", "Takeda", 58000, "Calcium with vitamin D3.", 0, "bottle"),
            ("Omega-3", "Solgar", 135000, "Fish oil for heart and brain health.", 0, "bottle"),
        ],
    },
    "Personal care": {
        "Skin care": [
            ("Bepanthen cream", "Bayer", 56000, "For dry and cracked skin.", 0, "tube"),
            ("Panthenol spray", "Ratiopharm", 47000, "For burns and skin damage.", 0, "bottle"),
            ("Levomekol ointment", "Nizhpharm", 15000, "Wound healing ointment.", 0, "tube"),
        ],
        "Oral care": [
            ("Lacalut Active", "Dr. Theiss", 32000, "Toothpaste that strengthens gums.", 0, "tube"),
            ("Listerine 250 ml", "Johnson & Johnson", 39000, "Mouthwash.", 0, "bottle"),
        ],
    },
    "Medical supplies": {
        "Medical devices": [
            ("Omron M2 blood pressure monitor", "Omron", 520000, "Automatic blood pressure monitor.", 0, "device"),
            ("Digital thermometer", "Microlife", 45000, "Fast and accurate temperature reading.", 0, "device"),
            ("Pulse oximeter", "Armed", 180000, "Measures blood oxygen and pulse.", 0, "device"),
        ],
        "Bandages and dressings": [
            ("Sterile bandage 7x14", "Lekko", 5000, "Sterile gauze bandage.", 0, "box"),
            ("Plaster set", "Hansaplast", 22000, "Plasters in assorted sizes.", 0, "box"),
            ("Medical masks (50 pcs)", "MedPoint", 25000, "Three-layer disposable masks.", 0, "box"),
        ],
    },
}
banners = [
    ("Beat the flu season", "Everything for colds and flu in one place", "#0284c7", "#22d3ee", "Cold and flu", None),
    ("Vitamins -15%", "Get your immunity ready for winter", "#059669", "#a3e635", "Vitamins", None),
    ("Health checks at home", "Blood pressure monitors and thermometers with delivery", "#7c3aed", "#f472b6", "Medical devices", None),
]
