import sqlite3

DB_NAME = "labellens.db"

def init_db():
    """Initializes the SQLite database tables and populates additive reference data."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS additives (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code_or_name TEXT UNIQUE,
            common_name TEXT,
            category TEXT,
            explanation TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT,
            raw_ingredients TEXT,
            summary_status TEXT,
            scanned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    sample_data = [
        # --- HARAM / NON-HALAL ('halal_haram') ---
        ("PORK", "Pork", "halal_haram", "Derived from pig; strictly forbidden in Islam."),
        ("BACON", "Bacon", "halal_haram", "Pig meat product; strictly forbidden in Islam."),
        ("LARD", "Lard", "halal_haram", "Fat derived from pig abdomen; strictly forbidden in Islam."),
        ("E120", "Carmine / Cochineal", "halal_haram", "Red pigment extracted from crushed cochineal insects. Considered Haram."),
        ("CARMINE", "Carmine (E120)", "halal_haram", "Red pigment extracted from crushed cochineal insects."),
        ("COCHINEAL", "Cochineal (E120)", "halal_haram", "Insect-derived red coloring agent."),
        ("E441", "Gelatin", "halal_haram", "Gelling agent often derived from pork or non-Halal animal sources."),
        ("GELATIN", "Gelatin (E441)", "halal_haram", "Protein from animal collagen; avoid unless Halal certified."),
        ("E542", "Bone Phosphate", "halal_haram", "Anti-caking agent derived from animal bones."),
        ("E920", "L-Cysteine", "halal_haram", "Dough conditioner frequently derived from animal hair or feathers."),
        ("ALCOHOL", "Alcohol", "halal_haram", "Intoxicating substance; prohibited in food formulations."),
        ("ETHANOL", "Ethanol", "halal_haram", "Pure alcohol solvent or fermentation byproduct."),
        ("TALLOW", "Tallow", "halal_haram", "Rendered beef/mutton fat; Haram unless Halal-slaughtered."),

        # --- DOUBTFUL / MUSHBOOH ('doubtful') ---
        ("E471", "Mono- and diglycerides", "doubtful", "Emulsifier that may be plant or animal sourced. Verify Halal status."),
        ("E472", "Esters of mono- and diglycerides", "doubtful", "Requires plant certification."),
        ("E472A", "Acetic acid esters (E472a)", "doubtful", "Source can be plant oil or animal fat."),
        ("E472B", "Lactic acid esters (E472b)", "doubtful", "May originate from animal fats."),
        ("E472E", "DATEM (E472e)", "doubtful", "Dough strengthener; fatty acids can be plant or animal derived."),
        ("E476", "PGPR (E476)", "doubtful", "Emulsifier in chocolates; verify glycerol source."),
        ("E481", "Sodium stearoyl-2-lactylate", "doubtful", "May use animal stearic acid."),
        ("E482", "Calcium stearoyl-2-lactylate", "doubtful", "May use animal fats."),
        ("E491", "Sorbitan monostearate", "doubtful", "Stearic acid source must be plant origin."),
        ("E904", "Shellac", "doubtful", "Glazing resin secreted by lac bugs; disputed Halal status."),
        ("RENNET", "Animal Rennet", "doubtful", "Enzyme for coagulation; source may be non-Halal animal stomach."),
        ("WHEY POWDER", "Whey Powder", "doubtful", "Dairy byproduct; check whether microbial or animal rennet was used."),
        ("E631", "Disodium inosinate", "doubtful", "Flavor enhancer; can be meat/fish-derived or plant-fermented."),
        ("E627", "Disodium guanylate", "doubtful", "Flavor enhancer; verify plant/yeast vs fish origin."),

        # --- HIDDEN SUGARS ('sugar') ---
        ("SUGAR", "Sucrose (Table Sugar)", "sugar", "Refined sugar; causes rapid blood glucose spikes."),
        ("LIQUID CORN SUGAR", "High-Fructose Corn Syrup", "sugar", "Hidden liquid sugar; spikes blood glucose."),
        ("HIGH FRUCTOSE CORN SYRUP", "High-Fructose Corn Syrup (HFCS)", "sugar", "Concentrated sweetener linked to insulin resistance."),
        ("HFCS", "High-Fructose Corn Syrup", "sugar", "Abbreviation for high-fructose corn syrup."),
        ("GLUCOSE SYRUP", "Glucose Syrup", "sugar", "Concentrated sugar syrup with very high glycemic index."),
        ("LIQUID GLUCOSE", "Liquid Glucose", "sugar", "Common hidden sugar in biscuits and candies."),
        ("MALTODEXTRIN", "Maltodextrin", "sugar", "Very high glycemic index carbohydrate (GI: 110–136)."),
        ("CORN SYRUP", "Corn Syrup", "sugar", "Glucose-rich sweetener causing heavy glycemic impact."),
        ("DEXTROSE", "Dextrose", "sugar", "Simple sugar chemically identical to glucose."),
        ("FRUCTOSE", "Fructose", "sugar", "Fruit sugar; high intake stresses liver and insulin sensitivity."),
        ("SUCROSE", "Sucrose", "sugar", "Standard table sugar."),
        ("INVERT SUGAR", "Invert Sugar", "sugar", "Mixture of glucose and fructose."),
        ("MALTOSE", "Maltose", "sugar", "Malt sugar with high glycemic index."),
        ("STARCH POWDER", "Modified Food Starch", "sugar", "Refined starch that converts quickly into glucose."),
        ("CORN STARCH", "Corn Starch", "sugar", "High-glycemic refined carbohydrate filler."),

        # --- ALLERGENS ('allergen') ---
        ("PEANUT", "Peanuts", "allergen", "Severe food allergen; anaphylaxis risk."),
        ("PEANUTS", "Peanuts", "allergen", "Severe food allergen."),
        ("PEANUT OIL", "Peanut Oil", "allergen", "Derived from peanuts; allergen risk."),
        ("ALMOND", "Almonds", "allergen", "Tree nut allergen."),
        ("WALNUT", "Walnuts", "allergen", "Tree nut allergen."),
        ("CASHEW", "Cashews", "allergen", "Tree nut allergen."),
        ("HAZELNUT", "Hazelnuts", "allergen", "Tree nut allergen."),
        ("SOY", "Soy", "allergen", "Common legume allergen."),
        ("SOYA FLOUR", "Soy Flour", "allergen", "Soybean-derived allergen."),
        ("SOY LECITHIN", "Soy Lecithin (E322)", "allergen", "Soy-derived emulsifier; allergen."),
        ("WHEAT FLOUR", "Wheat Flour (Gluten)", "allergen", "Contains gluten; unsafe for celiac disease."),
        ("GLUTEN", "Wheat Gluten", "allergen", "Triggers celiac disease and gluten sensitivity."),
        ("SKIMMED MILK POWDER", "Skimmed Milk Powder", "allergen", "Contains dairy proteins and lactose."),
        ("MILK SOLIDS", "Milk Solids", "allergen", "Concentrated dairy allergen."),
        ("LACTOSE", "Lactose", "allergen", "Milk sugar; causes lactose intolerance symptoms."),
        ("EGG POWDER", "Egg Powder", "allergen", "Common egg allergen."),
        ("SESAME SEEDS", "Sesame Seeds", "allergen", "Major seed allergen."),
        ("SULPHUR DIOXIDE", "Sulphur Dioxide (E220)", "allergen", "Preservative that can trigger asthma."),

        # --- SAFE / GENERALLY HALAL ('safe') ---
        ("E621", "Monosodium Glutamate (MSG)", "safe", "Flavor enhancer; Halal when plant-fermented."),
        ("CITRIC ACID", "Citric Acid (E330)", "safe", "Safe organic acid preservative and flavoring."),
        ("E330", "Citric Acid", "safe", "Safe acidity regulator."),
        ("SODIUM BENZOATE", "Sodium Benzoate (E211)", "safe", "Common Halal preservative."),
        ("E211", "Sodium Benzoate", "safe", "Safe synthetic preservative."),
        ("POTASSIUM SORBATE", "Potassium Sorbate (E202)", "safe", "Halal antimicrobial preservative."),
        ("E202", "Potassium Sorbate", "safe", "Safe preservative."),
        ("E500", "Baking Soda / Sodium Carbonate", "safe", "Safe mineral raising agent."),
        ("E503", "Ammonium Bicarbonate", "safe", "Safe raising agent used in biscuits."),
        ("E100", "Curcumin (Turmeric)", "safe", "Natural plant-based yellow coloring."),
        ("E160A", "Beta-Carotene", "safe", "Natural orange plant pigment."),
        ("E412", "Guar Gum", "safe", "Plant-based thickener from guar beans."),
        ("E415", "Xanthan Gum", "safe", "Plant-fermented stabilizer."),
        ("E440", "Pectin", "safe", "Fruit-derived gelling agent (Halal gelatin alternative)."),
        ("PALM OIL", "Refined Palm Oil", "safe", "Plant-based vegetable oil; Halal.")
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO additives (code_or_name, common_name, category, explanation)
        VALUES (?, ?, ?, ?)
    """, sample_data)

    conn.commit()
    conn.close()


def save_to_history(product_name, raw_ingredients, results):
    """Counts Red/Yellow/Green items from analyzer results and saves to scan_history."""
    red_count = sum(1 for r in results if r["color"] == "red")
    yellow_count = sum(1 for r in results if r["color"] == "yellow")
    green_count = sum(1 for r in results if r["color"] == "green")
    summary_status = f"🔴 {red_count} Avoid | 🟡 {yellow_count} Caution | 🟢 {green_count} Safe"

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO scan_history (product_name, raw_ingredients, summary_status)
        VALUES (?, ?, ?)
    """, (product_name or "Unnamed Product", raw_ingredients, summary_status))
    conn.commit()
    conn.close()


def clear_history():
    """Removes all recorded entries from the scan_history table."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM scan_history")
    conn.commit()
    conn.close()