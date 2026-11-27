import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Fabric GSM Calculator",
    page_icon="🧵",
    layout="centered"
)

st.markdown("""
<style>
.stApp {background: #f5f8fc;}
.block-container {padding-top: 2rem; max-width: 950px;}
.hero {
  background: linear-gradient(120deg, #12345a, #247ba0);
  color: white; padding: 1.5rem; border-radius: 16px; margin-bottom: 1.2rem;
}
.hero h1 {color: white; margin: 0 0 .35rem 0;}
.hero p {color: #eaf4fb; margin: 0;}
.result-card {
  padding: 1rem; border-radius: 14px; background: white;
  border: 1px solid #e2eaf2;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>🧵 Fabric GSM Calculator</h1>
  <p>Estimate woven fabric weight from EPI, PPI, warp count and weft count.</p>
</div>
""", unsafe_allow_html=True)

st.write("Enter the fabric construction details below to calculate the estimated fabric GSM.")

with st.sidebar:
    st.header("About")
    st.write("This calculator estimates the theoretical weight of woven fabric using yarn count and thread density.")
    st.caption("Student Project · Roll No. 25TE002")
    st.caption("Department of Textile Engineering")

st.subheader("1. Fabric Parameters")
a, b = st.columns(2)
with a:
    epi = st.number_input("EPI (Ends Per Inch)", min_value=1.0, max_value=500.0, value=60.0, step=1.0)
    warp_count = st.number_input("Warp Yarn Count", min_value=0.1, max_value=500.0, value=30.0, step=0.5)
with b:
    ppi = st.number_input("PPI (Picks Per Inch)", min_value=1.0, max_value=500.0, value=50.0, step=1.0)
    weft_count = st.number_input("Weft Yarn Count", min_value=0.1, max_value=500.0, value=30.0, step=0.5)

count_system = st.selectbox(
    "Yarn count system",
    ["Ne (English Cotton Count)", "Tex"],
    help="Select the unit used for both warp and weft yarn counts."
)

st.subheader("2. Crimp Allowance")
st.caption("Crimp is the extra yarn length caused by interlacement in woven fabric.")
c1, c2 = st.columns(2)
with c1:
    warp_crimp = st.number_input("Warp crimp (%)", min_value=0.0, max_value=30.0, value=5.0, step=0.5)
with c2:
    weft_crimp = st.number_input("Weft crimp (%)", min_value=0.0, max_value=30.0, value=5.0, step=0.5)

if count_system.startswith("Ne"):
    warp_tex = 590.5 / warp_count
    weft_tex = 590.5 / weft_count
    count_note = "Ne converted to Tex using Tex = 590.5 ÷ Ne."
else:
    warp_tex = warp_count
    weft_tex = weft_count
    count_note = "Tex values are used directly."

# Yarn length per square metre:
# EPI or PPI * 39.37 threads/picks per metre; mass = length * Tex / 1000.
warp_gsm = (epi * 39.37 * warp_tex / 1000) * (1 + warp_crimp / 100)
weft_gsm = (ppi * 39.37 * weft_tex / 1000) * (1 + weft_crimp / 100)
total_gsm = warp_gsm + weft_gsm

if total_gsm < 150:
    category = "Light"
    explanation = "Generally suitable for lightweight fabric applications."
elif total_gsm <= 300:
    category = "Medium"
    explanation = "Generally suitable for medium-weight fabric applications."
else:
    category = "Heavy"
    explanation = "Generally suitable for heavyweight fabric applications."

st.divider()
st.subheader("3. Calculation Result")
r1, r2, r3 = st.columns(3)
r1.metric("Estimated Fabric GSM", f"{total_gsm:.2f} g/m²")
r2.metric("Fabric Category", category)
r3.metric("Total Weight", f"{total_gsm:.2f} g/m²")

st.info(explanation)

left, right = st.columns(2)
with left:
    st.markdown("**Warp contribution**")
    st.metric("Warp GSM", f"{warp_gsm:.2f} g/m²")
with right:
    st.markdown("**Weft contribution**")
    st.metric("Weft GSM", f"{weft_gsm:.2f} g/m²")

fig, ax = plt.subplots(figsize=(6, 2.8))
ax.barh(["Warp", "Weft"], [warp_gsm, weft_gsm])
ax.set_xlabel("Weight contribution (g/m²)")
ax.set_title("Warp and Weft GSM Contribution")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
st.pyplot(fig, use_container_width=True)

with st.expander("Show calculation method"):
    st.write(count_note)
    st.markdown("**Step 1: Convert yarn count to Tex**")
    if count_system.startswith("Ne"):
        st.latex(r"Tex = \\frac{590.5}{Ne}")
    else:
        st.write("Tex = entered yarn count")
    st.markdown("**Step 2: Calculate warp contribution**")
    st.latex(r"Warp\\ GSM = \\frac{EPI \\times 39.37 \\times Warp\\ Tex}{1000} \\times (1 + Warp\\ Crimp/100)")
    st.markdown("**Step 3: Calculate weft contribution**")
    st.latex(r"Weft\\ GSM = \\frac{PPI \\times 39.37 \\times Weft\\ Tex}{1000} \\times (1 + Weft\\ Crimp/100)")
    st.markdown("**Step 4: Total estimated fabric GSM**")
    st.latex(r"Fabric\\ GSM = Warp\\ GSM + Weft\\ GSM")
    st.caption("The result is a theoretical estimate. Actual fabric GSM can vary due to finishing, shrinkage, sizing, moisture and construction differences.")

st.caption("Category guide used in this student app: Light < 150 GSM · Medium 150–300 GSM · Heavy > 300 GSM. These are simple indicative ranges, not universal textile standards.")
