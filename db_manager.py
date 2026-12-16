import sqlite3
DB_NAME= "labellens.db"

def init_db():
        #Initializes the database tables and populates baseline ingredient reference data.
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS ingredients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            category TEXT,
            risk_level TEXT,
            description TEXT
        )
    """)

            
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            product_name TEXT,
            overall_status TEXT,
            ingredients_found TEXT
        )
    """)

        sample_data = [
        # Haram / Non-Halal Ingredients
        ("pork", "Haram", "High", "Derived from pig; strictly forbidden in Islam."),
        ("bacon", "Haram", "High", "Pig meat product; strictly forbidden in Islam."),
        ("lard", "Haram", "High", "Fat derived from pig abdomen; strictly forbidden in Islam."),
        ("gelatin", "Mushbooh", "Medium", "Gelling agent; non-Halal if derived from porcine sources."),
        ("pepsin", "Mushbooh", "Medium", "Digestive enzyme often extracted from pig stomachs."),
        ("rennet", "Mushbooh", "Medium", "Enzyme for coagulation; source may be non-halal slaughtered calf or porcine."),
        ("carmine", "Mushbooh", "Medium", "Red pigment (E120) extracted from crushed cochineal insects; disputed Halal status."),
        ("cochineal", "Mushbooh", "Medium", "Insect-derived red coloring agent (E120); disputed among scholars."),
        ("e120", "Mushbooh", "Medium", "Carmine/Cochineal extract insect dye."),
        ("e441", "Mushbooh", "Medium", "Gelatin food additive code."),
        ("e542", "Mushbooh", "Medium", "Bone phosphate derived from animal bones."),
        ("e904", "Mushbooh", "Medium", "Shellac resin secreted by female lac bugs; disputed halal status."),
        ("alcohol", "Intoxicant", "High", "Intoxicating substance; prohibited in food formulations."),
        ("ethanol", "Intoxicant", "High", "Pure alcohol solvent or fermentation byproduct."),
        ("rum flavor", "Intoxicant", "High", "Alcoholic flavor profile; strictly non-Halal."),
        ("beer extract", "Intoxicant", "High", "Alcoholic beverage extract."),

        # Emulsifiers with Potential Animal Origin (Mushbooh)
        ("e471", "Mushbooh", "Medium", "Mono- and diglycerides of fatty acids; may be animal or plant sourced."),
        ("e472", "Mushbooh", "Medium", "Esters of mono- and diglycerides; requires plant certification."),
        ("e473", "Mushbooh", "Medium", "Sucrose esters of fatty acids; animal or vegetable origin."),
        ("e475", "Mushbooh", "Medium", "Polyglycerol esters of fatty acids."),
        ("e476", "Mushbooh", "Medium", "Polyglycerol polyricinoleate; usually plant-derived but verify."),
        ("e477", "Mushbooh", "Medium", "Propane-1,2-diol esters of fatty acids."),
        ("e481", "Mushbooh", "Medium", "Sodium stearoyl-2-lactylate; may use animal stearic acid."),
        ("e482", "Mushbooh", "Medium", "Calcium stearoyl-2-lactylate; may use animal fats."),
        ("e483", "Mushbooh", "Medium", "Stearyl tartrate; verify fatty acid origin."),
        ("e491", "Mushbooh", "Medium", "Sorbitan monostearate; stearic acid source must be certified plant origin."),
        ("mono and diglycerides", "Mushbooh", "Medium", "Common emulsifier; plant or animal origin."),

        # Hidden Sugars & Diabetic Risk Factors
        ("sugar", "Sugar", "High", "Refined sucrose; causes rapid blood glucose spikes."),
        ("high fructose corn syrup", "Sugar", "High", "Concentrated sweetener linked to insulin resistance."),
        ("hfcs", "Sugar", "High", "High fructose corn syrup abbreviation."),
        ("maltodextrin", "Sugar", "High", "Very high glycemic index carbohydrate (GI: 110-136)."),
        ("corn syrup", "Sugar", "High", "Glucose-rich sweetener causing heavy glycemic impact."),
        ("dextrose", "Sugar", "High", "Pure glucose variant; rapidly elevates blood sugar."),
        ("fructose", "Sugar", "Medium", "Fruit sugar; metabolizes in liver, induces triglycerides."),
        ("glucose", "Sugar", "High", "Simple sugar directly entering bloodstream."),
        ("sucrose", "Sugar", "High", "Table sugar component."),
        ("invert sugar", "Sugar", "High", "Mixture of glucose and fructose."),
        ("maltose", "Sugar", "High", "Malt sugar with high glycemic index."),
        ("agave nectar", "Sugar", "Medium", "High fructose liquid sweetener."),
        ("cane juice crystals", "Sugar", "High", "Unrefined sugar with similar glycemic profile."),
        ("molasses", "Sugar", "Medium", "Byproduct of sugar refining with moderate-high GI."),
        ("barley malt", "Sugar", "High", "Sweetener high in maltose."),

        # Common Allergens
        ("peanut", "Allergen", "High", "Common severe allergen; can trigger fatal anaphylaxis."),
        ("peanuts", "Allergen", "High", "Severe peanut allergen variant."),
        ("tree nut", "Allergen", "High", "Tree nut group allergen."),
        ("almond", "Allergen", "High", "Tree nut allergen."),
        ("walnut", "Allergen", "High", "Tree nut allergen."),
        ("cashew", "Allergen", "High", "Tree nut allergen."),
        ("pistachio", "Allergen", "High", "Tree nut allergen."),
        ("hazelnut", "Allergen", "High", "Tree nut allergen."),
        ("soy", "Allergen", "Medium", "Legume allergen widely used in processed foods."),
        ("soya", "Allergen", "Medium", "Soy allergen spelling variant."),
        ("soy lecithin", "Allergen", "Medium", "Soy-derived emulsifier; triggers sensitive allergies."),
        ("wheat", "Allergen", "Medium", "Gluten-containing grain allergen."),
        ("gluten", "Allergen", "High", "Protein group causing severe issues for Celiac disease."),
        ("milk", "Allergen", "Medium", "Dairy allergen causing lactose intolerance or casein reaction."),
        ("whey", "Allergen", "Medium", "Dairy protein byproduct."),
        ("casein", "Allergen", "Medium", "Primary milk protein allergen."),
        ("egg", "Allergen", "Medium", "Common food allergen in baked goods."),
        ("eggs", "Allergen", "Medium", "Plural egg allergen variant."),
        ("fish", "Allergen", "High", "Marine vertebrate allergen."),
        ("shellfish", "Allergen", "High", "Crustacean allergen; frequent cause of anaphylaxis."),
        ("crustacean", "Allergen", "High", "Shellfish allergen category."),
        ("sesame", "Allergen", "High", "Recognized major seed allergen."),
        ("sulfites", "Allergen", "Medium", "Chemical preservative triggering respiratory asthma."),
        ("sulphites", "Allergen", "Medium", "British spelling variant for preservative."),
        ("mustard", "Allergen", "Medium", "Condiment seed allergen."),

        # Artificial Additives & Chemical Preservatives
        ("msg", "Additive", "Medium", "Monosodium glutamate (E621); flavor enhancer."),
        ("monosodium glutamate", "Additive", "Medium", "Full name for E621 flavor enhancer."),
        ("e621", "Additive", "Medium", "Monosodium glutamate additive code."),
        ("aspartame", "Additive", "Medium", "Artificial non-nutritive sweetener (E951)."),
        ("e951", "Additive", "Medium", "Aspartame additive code."),
        ("acesulfame potassium", "Additive", "Medium", "Calorie-free artificial sweetener (E950)."),
        ("acesulfame k", "Additive", "Medium", "Common abbreviation for Acesulfame Potassium."),
        ("sucralose", "Additive", "Low", "Non-nutritive chlorinated artificial sweetener."),
        ("sodium benzoate", "Additive", "Medium", "Preservative (E211) commonly used in acidic foods."),
        ("e211", "Additive", "Medium", "Sodium benzoate additive code."),
        ("potassium sorbate", "Additive", "Low", "Antimicrobial food preservative (E202)."),
        ("e202", "Additive", "Low", "Potassium sorbate code."),
        ("bha", "Additive", "Medium", "Butylated hydroxyanisole synthetic antioxidant."),
        ("bht", "Additive", "Medium", "Butylated hydroxytoluene synthetic antioxidant."),
        ("tartrazine", "Additive", "Medium", "Synthetic yellow azo dye (E102); triggers hyperactivity."),
        ("e102", "Additive", "Medium", "Tartrazine dye code."),
        ("allura red", "Additive", "Medium", "Synthetic red azo dye (E129)."),
        ("e129", "Additive", "Medium", "Allura red dye code."),
        ("sunset yellow", "Additive", "Medium", "Synthetic orange-yellow dye (E110)."),
        ("e110", "Additive", "Medium", "Sunset yellow dye code."),
        ("titanium dioxide", "Additive", "High", "Whitening pigment (E171); banned in EU food products.")
    ]

        cursor.executemany("""
        INSERT OR IGNORE INTO ingredients (name, category, risk_level, description)
        VALUES (?, ?, ?, ?)
    """, sample_data)

        conn.commit()
        conn.close()

        def save_to_history(product_name, overall_status, ingredients_found):
            """Appends an analyzed scan entry into the local database history table."""
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute("""
            INSERT INTO scan_history (product_name, overall_status, ingredients_found)
            VALUES (?, ?, ?)
            """, (product_name, overall_status, ingredients_found))
            conn.commit()
            conn.close()


        def clear_history():
            """Removes all recorded entries from the scan history table."""
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM scan_history")
            conn.commit()
            conn.close()



        
            
            
            
            
