# app.py (updated - no streamlit_extras.colored_header usage)
import streamlit as st
from PIL import Image
from caption_generator import generate_captions
from image_utils import dominant_color, rgb_to_mood
from song_suggester import suggest_songs

# try to import rain animation, if available
try:
    from streamlit_extras.let_it_rain import rain
    RAIN_AVAILABLE = True
except Exception:
    RAIN_AVAILABLE = False

st.set_page_config(page_title="AI Caption Generator", layout="wide")
st.title("📸 AI Caption & Song Suggester")

col1, col2 = st.columns([1, 2])

with col1:
    st.header("🖼️ Upload / Describe Your Picture")
    uploaded = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    description = st.text_area("Or describe your picture below 👇", max_chars=300)
    mode = st.radio(
        "Choose What You Want to Generate",
        ["All", "Captions Only", "Story Only", "Songs Only"],
        horizontal=True
    )
    generate_btn = st.button("✨ Generate Results", use_container_width=True)

with col2:
    st.header("🎨 Results & Suggestions")
    output_area = st.empty()

def section_header(label: str, description: str, gradient: str):
    """
    Render a custom section header with a gradient underline.
    gradient: CSS gradient string (e.g. 'linear-gradient(90deg,#8e2de2,#4a00e0)')
    """
    st.markdown(
        f"""
        <div style="margin-top:12px; margin-bottom:6px;">
            <div style="display:flex; align-items:center; gap:12px;">
                <h3 style="margin:0; padding:0;">{label}</h3>
                <div style="color:var(--secondary-text-color, #9aa3b2); font-size:13px;">{description}</div>
            </div>
            <div style="height:6px; border-radius:6px; margin-top:8px; background: {gradient};"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

if generate_btn:
    if not uploaded and not description:
        st.warning("⚠️ Please upload an image or write a description first.")
    else:
        mood = "neutral"
        if uploaded:
            image = Image.open(uploaded)
            st.image(image, caption="📷 Uploaded Image", use_column_width=True)
            dom_rgb = dominant_color(image)
            mood = rgb_to_mood(dom_rgb)
            st.markdown(f"**🧠 Detected Mood:** `{mood.capitalize()}`")

        desc = description if description else "No description provided"

        with st.spinner("🪄 Generating AI Results..."):
            if mode in ["All", "Captions Only", "Story Only"]:
                data = generate_captions(desc, mood)

        # --- CAPTIONS SECTION ---
        if mode in ["All", "Captions Only"]:
            section_header(
                label="🎯 Captions by Genre",
                description="Different caption styles generated using AI",
                gradient="linear-gradient(90deg,#8e2de2,#4a00e0)"
            )

            for genre, texts in data["captions"].items():
                # Use expanders for each genre
                with st.expander(f"✨ {genre.capitalize()} Style", expanded=False):
                    for t in texts:
                        st.markdown(f"""
                        <div style='
                            padding:12px;
                            border-radius:12px;
                            margin-bottom:10px;
                            border: 2px solid transparent;
                            background-image: linear-gradient(var(--background-color, #1e1e1e), var(--background-color, #1e1e1e)),
                                              linear-gradient(90deg, #8e2de2, #4a00e0);
                            background-origin: border-box;
                            background-clip: content-box, border-box;
                            color: var(--text-color, #f1f1f1);
                            font-size: 16px;
                            line-height: 1.6;
                        '>✨ {t}</div>
                        """, unsafe_allow_html=True)

        # --- SUMMARY & STORY SECTION ---
        if mode in ["All", "Story Only"]:
            section_header(
                label="📌 Summary",
                description="Quick AI-generated overview of your image",
                gradient="linear-gradient(90deg,#00c6ff,#0072ff)"
            )
            st.markdown(f"""
            <div style='
                padding:15px;
                border-radius:15px;
                border:2px solid transparent;
                background-image: linear-gradient(var(--background-color, #1e1e1e), var(--background-color, #1e1e1e)),
                                  linear-gradient(90deg, #00c6ff, #0072ff);
                background-origin: border-box;
                background-clip: content-box, border-box;
                color: var(--text-color, #ffffff);
                font-size: 17px;
                line-height: 1.6;
            '>{data["summary"]}</div>
            """, unsafe_allow_html=True)

            section_header(
                label="📖 Story",
                description="Creative story generated from your image",
                gradient="linear-gradient(90deg,#43e97b,#38f9d7)"
            )
            st.markdown(f"""
            <div style='
                padding:15px;
                border-radius:15px;
                border:2px solid transparent;
                background-image: linear-gradient(var(--background-color, #1e1e1e), var(--background-color, #1e1e1e)),
                                  linear-gradient(90deg, #43e97b, #38f9d7);
                background-origin: border-box;
                background-clip: content-box, border-box;
                color: var(--text-color, #ffffff);
                font-size: 17px;
                line-height: 1.6;
            '>{data["story"]}</div>
            """, unsafe_allow_html=True)

        # --- SONG SECTION ---
        if mode in ["All", "Songs Only"]:
            section_header(
                label="🎵 Song Recommendations",
                description="Free tracks based on your image’s mood",
                gradient="linear-gradient(90deg,#ff758c,#ff7eb3)"
            )
            songs = suggest_songs(mood)

            for s in songs:
                st.markdown(f"""
                <div style='
                    padding:10px;
                    border-radius:12px;
                    margin-bottom:10px;
                    border:2px solid transparent;
                    background-image: linear-gradient(var(--background-color, #1e1e1e), var(--background-color, #1e1e1e)),
                                      linear-gradient(90deg, #ff758c, #ff7eb3);
                    background-origin: border-box;
                    background-clip: content-box, border-box;
                    color: var(--text-color, #fff);
                    font-size: 16px;
                    line-height: 1.5;
                '>🎶 {s}</div>
                """, unsafe_allow_html=True)

        # optional ambient animation
        if RAIN_AVAILABLE:
            try:
                rain(
                    emoji="✨",
                    font_size=20,
                    falling_speed=3,
                    animation_length="infinite",
                )
            except Exception:
                pass
