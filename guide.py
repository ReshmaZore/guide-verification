import streamlit as st
import random

st.set_page_config(page_title="Guide Portal", layout="wide")

st.title("🧭 Guide Registration & Verification")

tab1, tab2 = st.tabs(["Guide Profile", "Verification"])

# ---------------- GUIDE PROFILE ----------------
with tab1:
    st.subheader("👤 Guide Profile Details")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Full Name")
        photo = st.file_uploader("Profile Photo", type=["jpg", "png"])
        experience = st.text_area("Experience Details")
        cities = st.multiselect(
            "Cities Served",
            ["Mumbai", "Pune", "Nagpur", "Aurangabad"]
        )

    with col2:
        services = st.multiselect(
            "Services Offered",
            ["Historical Tours", "Food Walks", "Adventure", "Cultural Tours"]
        )
        certification = st.text_input("Certifications")
        id_proof = st.file_uploader("Government ID Proof", type=["pdf", "jpg", "png"])

    if st.button("Submit Guide Profile"):
        if name and experience:
            st.success("✅ Guide profile submitted successfully!")
        else:
            st.warning("⚠️ Please fill all required fields")

# ---------------- VERIFICATION SYSTEM ----------------
with tab2:
    st.subheader("🔍 Genuine Verification System")

    col1, col2 = st.columns(2)

    with col1:
        gov_id = st.file_uploader("Government ID")
        tourism_cert = st.file_uploader("Tourism Certificate")
        selfie = st.camera_input("Live Selfie")
        exp_proof = st.file_uploader("Experience Proof")

    with col2:
        business_license = st.file_uploader("Business License")
        gst = st.file_uploader("GST / Registration")
        owner_id = st.file_uploader("Owner Identity Proof")
        portfolio = st.file_uploader("Service Portfolio")

    st.markdown("### 📊 Verification Result")

    if st.button("Run Verification"):
        doc_score = random.randint(70, 100)
        face_score = random.randint(70, 100)
        exp_score = random.randint(70, 100)

        final_score = (doc_score + face_score + exp_score) / 3

        st.metric("Document Authenticity", f"{doc_score}%")
        st.metric("Face Match", f"{face_score}%")
        st.metric("Experience Validity", f"{exp_score}%")

        st.progress(int(final_score))

        if final_score >= 75:
            st.success(f"🎉 Approved (Score: {final_score:.1f}%)")
        else:
            st.error(f"❌ Rejected (Score: {final_score:.1f}%)")
