import streamlit as st
from database.db import create_users_table
from database.auth_service import register_user, login_user
from services.recommendation_service import generate_recommendation

# ---------------- Create DB Table ---------------- #
create_users_table()

# ---------------- Page Config ---------------- #
st.set_page_config(page_title="Style Sence", page_icon="👗", layout="wide")

# ---------------- Session Setup ---------------- #
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None

# ---------------- Authentication Functions ---------------- #
def signup():
    st.subheader("📝 Sign Up")
    new_user = st.text_input("Create Username")
    new_pass = st.text_input("Create Password", type="password")

    if st.button("Sign Up"):
        if register_user(new_user, new_pass):
            st.success("Account created successfully! Please login.")
        else:
            st.error("Username already exists.")

def login():
    st.subheader("🔐 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if login_user(username, password):
            st.session_state.logged_in = True
            st.session_state.user = username
            st.success("Login successful!")
        else:
            st.error("Invalid credentials")

def logout():
    st.session_state.logged_in = False
    st.session_state.user = None
    st.success("Logged out successfully")

# ---------------- Main App ---------------- #
st.title("👗 Style Sence - AI Fashion Stylist")

if not st.session_state.logged_in:

    menu = st.sidebar.selectbox("Select Option", ["Login", "Sign Up"])

    if menu == "Login":
        login()
    else:
        signup()

else:
    # Sidebar Profile
    st.sidebar.write(f"👤 Logged in as: {st.session_state.user}")
    if st.sidebar.button("Logout"):
        logout()

    st.subheader("📸 Capture or Upload Your Photo")

    camera_image = st.camera_input("Take a photo")
    uploaded_image = st.file_uploader("Or Upload Image", type=["jpg", "png"])

    st.subheader("✨ Select Preferences")

    gender = st.radio("Gender", ["Male", "Female"])
    body_shape = st.selectbox(
        "Body Shape",
        ["Slim", "Athletic", "Average", "Plus Size"]
    )
    occasion = st.selectbox("Occasion", ["Casual", "Office", "Party", "Wedding"])

    if st.button("Generate Recommendation"):

        st.success("Generating AI Recommendation... Please wait...")

        # Show uploaded image
        if camera_image:
            st.image(camera_image, caption="Captured Image", use_container_width=True)
        elif uploaded_image:
            st.image(uploaded_image, caption="Uploaded Image", use_container_width=True)

        # 🔥 Hybrid AI Call
        text_result, image_result = generate_recommendation(
            gender,
            body_shape,
            occasion
        )

        # ---------------- Show Styling Advice ---------------- #
        st.subheader("✨ Styling Advice")
        st.markdown(text_result)

        # ---------------- Show AI Generated Image SAFELY ---------------- #
        st.subheader("🖼 AI Generated Outfit")

        if isinstance(image_result, bytes):
            st.image(image_result, use_container_width=True)
        else:
            st.error(image_result if image_result else "Image generation failed.") 