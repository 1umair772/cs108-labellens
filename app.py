ICT project Code:
import sqlite3
import streamlit as st
from PIL import Image

# Import functions written by your teammates
from db_manager import DB_NAME, init_db, save_to_history, clear_history
from ocr_pipeline import preprocess_image, extract_text_from_image
from analyzer import analyze_ingredients


def main():
    # 1. Page setup & database initialization
    st.set_page_config(page_title="LabelLens", page_icon="🔍", layout="centered")
    init_db()

    st.title("🔍 LabelLens: Food Ingredient Scanner")
    st.caption("Check packaged food ingredients & E-numbers for Halal status, hidden sugars, and allergens.")

    # Create two tabs: one for scanning, one for past history
    tab_scan, tab_history = st.tabs(["📸 Scan & Analyze", "📜 Scan History"])

    # =========================================================
    # TAB 1: SCANNER & ANALYSIS
    # =========================================================
    with tab_scan:
        # Step 1: Dietary Preference Checkboxes
        st.subheader("1. Select Your Dietary Preferences")
        c1, c2, c3 = st.columns(3)
        prefs = {
            "halal": c1.checkbox("Halal Check", value=True),
            "diabetes": c2.checkbox("Diabetic / Sugar", value=True),
            "allergies": c3.checkbox("Allergies", value=True),
        }

        # Step 2: Upload or Capture Image0p;ol
        st.subheader("2. Upload or Capture Ingredients Label")
        mode = st.radio("Image source:", ["Upload Image", "Use Webcam"], horizontal=True)

        img_file = (
            st.file_uploader("Upload label photo", type=["jpg", "jpeg", "png"])
            if mode == "Upload Image"
            else st.camera_input("Take a photo of the label")
        )         

        if img_file is not None:
            raw_img = Image.open(img_file)
            clean_img = preprocess_image(raw_img)  # Umair's OpenCV function

            col_left, col_right = st.columns(2)
            col_left.image(raw_img, caption="Original Image", use_container_width=True)
            col_right.image(clean_img, caption="OpenCV Enhanced", use_container_width=True)

            if st.button("Extract Text with OCR"):
                with st.spinner("Reading text..."):
                    st.session_state["ocr_text"] = extract_text_from_image(clean_img)

        # Step 3: Verify/Edit Text & Run Analysis
        st.subheader("3. Verify Text & Analyze")
        sample_ingredients = (
            "Wheat Flour, Palm Oil, Liquid Glucose, Maltodextrin, Skimmed Milk Powder, "
            "Whey Powder, E471, E476, E500, E503, Soy Lecithin, E120, E62I"
        )
        ingredients_text = st.text_area(
            "Edit any OCR typos below (or test with the pre-loaded biscuit sample):",
            value=st.session_state.get("ocr_text", sample_ingredients),
            height=100,
        )
        product_name = st.text_input("Product Name (optional)", placeholder="e.g., Chocolate Chip Biscuits")

        if st.button("Analyze Ingredients", type="primary"):
            results = analyze_ingredients(ingredients_text, prefs)  # Raamis's analyzer function
            save_to_history(product_name, ingredients_text, results)  # Raamis's DB function

            # Count Red, Yellow, and Green items
            red_count = sum(1 for r in results if r["color"] == "red")
            yellow_count = sum(1 for r in results if r["color"] == "yellow")
            green_count = sum(1 for r in results if r["color"] == "green")

            st.subheader("4. Results")
            m1, m2, m3 = st.columns(3)
            m1.metric("🔴 Avoid", red_count)
            m2.metric("🟡 Caution / Unverified", yellow_count)
            m3.metric("🟢 Safe", green_count)

            # Display color-coded cards for each ingredient
            for item in results:
                msg = f"**{item['input']}** → {item['matched']} | **{item['status']}**\n\n{item['explanation']}"
                if item["color"] == "red":
                    st.error(f"🔴 {msg}")
                elif item["color"] == "yellow":
                    st.warning(f"🟡 {msg}")
                else:
                    st.success(f"🟢 {msg}")

    # =========================================================
    # TAB 2: SCAN HISTORY
    # =========================================================
    with tab_history:
        top_left, top_right = st.columns([3, 1])
        top_left.subheader("Previously Scanned Products")
        if top_right.button("🗑️ Clear History"):
            clear_history()
            st.rerun()

        conn = sqlite3.connect(DB_NAME)
        rows = conn.execute(
            "SELECT product_name, raw_ingredients, summary_status, scanned_at FROM scan_history ORDER BY id DESC"
        ).fetchall()
        conn.close()

        if not rows:
            st.info("No scans saved yet.")
        else:
            for name, raw_ing, status, timestamp in rows:
                with st.expander(f"**{name}** — {status} ({timestamp})"):
                    st.write(f"**Ingredients:** {raw_ing}")


if __name__ == "__main__":
    main()