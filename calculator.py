import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="SimGolfLab Projector Calculator",
    page_icon="⛳",
    layout="centered"
)

# --- TITLE & BRANDING ---
st.title("⛳ SimGolfLab Projector Calculator")
st.markdown("""
**Stop guessing where to drill.** Enter your screen width below to see exactly where to mount the most popular golf simulator projectors.
""")

st.divider()

# --- INPUT SECTION ---
col1, col2 = st.columns(2)

with col1:
    screen_width_ft = st.number_input(
        "Screen Width (Feet)", 
        min_value=5.0, 
        max_value=20.0, 
        value=10.0, 
        step=0.5,
        help="Measure the actual white screen area, not the frame."
    )

with col2:
    aspect_ratio = st.selectbox(
        "Aspect Ratio", 
        ("4:3 (Standard Golf)", "16:9 (Widescreen/Movies)", "1:1 (Square)"),
        help="Most golf sims use 4:3 to get more vertical height."
    )

# --- DATA: PROJECTOR THROW RATIOS ---
# Format: 'Name': [Min_Throw, Max_Throw]
# If Min and Max are same, it's a fixed lens.
projectors = {
    "BenQ TK700STi (4K Smart)": [0.90, 1.08],  # Added this one!
    "BenQ LK936ST (4K Laser Pro)": [0.81, 0.89],
    "Optoma GT1090HDR (Short Throw Laser)": [0.50, 0.50],
    "BenQ TH671ST (Budget 1080p)": [0.69, 0.83],
    "ViewSonic PX701-4K (Standard Throw - CAUTION)": [1.13, 1.47] 
}

# --- CALCULATION LOGIC ---
st.subheader(f"Results for a {screen_width_ft} ft Wide Screen")

for name, ratios in projectors.items():
    min_ratio = ratios[0]
    max_ratio = ratios[1]
    
    # Calculate Throw Distance (Distance = Width * Ratio)
    min_dist = screen_width_ft * min_ratio
    max_dist = screen_width_ft * max_ratio
    
    # Formatting for display (Feet and Inches)
    def format_dist(feet_float):
        ft = int(feet_float)
        inches = int((feet_float - ft) * 12)
        return f"{ft}' {inches}\""

    # --- DISPLAY CARDS ---
    with st.container():
        st.markdown(f"### **{name}**")
        
        # Logic for Fixed vs Zoom Lenses
        if min_ratio == max_ratio:
            st.info(f"🎯 **Mount Distance:** {format_dist(min_dist)} (Fixed Lens)")
            st.caption("This projector has no zoom. You must be precise.")
        else:
            st.success(f"↔️ **Mount Range:** {format_dist(min_dist)} — {format_dist(max_dist)}")
            st.caption(f"You have about {int((max_dist - min_dist)*12)} inches of wiggle room.")
        
        # SAFETY WARNINGS
        avg_dist = (min_dist + max_dist) / 2
        
        # Danger Zone (Directly overhead)
        if 6.0 < avg_dist < 8.5:
            st.warning("⚠️ **WARNING:** This mount distance is likely directly overhead. Ensure you have high ceilings (9ft+) or a shallow swing path.")
        
        # Shadow Zone (Too far back)
        if min_dist > 10.0:
             st.error("🛑 **SHADOW RISK:** This projector mounts 10+ feet back. If you stand 9 feet from the screen, your body will block the light.")

        st.divider()

# --- FOOTER / CTA ---
st.markdown("""
*Calculations are estimates based on manufacturer throw ratios. Always test before drilling.*
""")
st.info("Ready to build? [Get the full DIY Parts List at SimGolfLab.com](https://simgolflab.com)")
