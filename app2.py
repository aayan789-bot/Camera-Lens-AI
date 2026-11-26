
import streamlit as st

# ==========================================
# CAMERA & LENS AI - VERSION 3.0
# ==========================================

st.set_page_config(
    page_title="Camera & Lens AI",
    page_icon="📷",
    layout="wide"
)

# ---------- DESIGN ----------

st.markdown("""
<style>
.stApp {
    background: #10131b;
    color: white;
}
section[data-testid="stSidebar"] {
    background: #191f2b;
}
h1, h2, h3 {
    color: #ffffff;
}
div.stButton > button {
    background: #4169e1;
    color: white;
    border-radius: 10px;
    border: none;
    min-height: 42px;
}
div.stButton > button:hover {
    background: #6485f0;
    color: white;
}
[data-testid="stMetric"] {
    background: #1b2332;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------- CAMERA DATABASE ----------
# Sample information for the first prototype.

CAMERAS = [
    {
        "name": "Sony A6400",
        "brand": "Sony",
        "type": "Mirrorless",
        "sensor": "APS-C",
        "resolution": "24.2 MP",
        "video": "4K",
        "mount": "Sony E",
        "use": "Photography and video",
        "description": "Compact APS-C camera with fast autofocus."
    },
    {
        "name": "Sony ZV-E10 II",
        "brand": "Sony",
        "type": "Mirrorless",
        "sensor": "APS-C",
        "resolution": "26 MP",
        "video": "4K",
        "mount": "Sony E",
        "use": "Vlogging and video",
        "description": "Creator-focused camera with interchangeable lenses."
    },
    {
        "name": "Sony A7 IV",
        "brand": "Sony",
        "type": "Mirrorless",
        "sensor": "Full Frame",
        "resolution": "33 MP",
        "video": "4K",
        "mount": "Sony FE",
        "use": "Professional photography and video",
        "description": "Full-frame hybrid camera."
    },
    {
        "name": "Canon EOS R50",
        "brand": "Canon",
        "type": "Mirrorless",
        "sensor": "APS-C",
        "resolution": "24.2 MP",
        "video": "4K",
        "mount": "Canon RF-S",
        "use": "Beginners and creators",
        "description": "Lightweight camera for photography and video."
    },
    {
        "name": "Canon EOS R6 Mark II",
        "brand": "Canon",
        "type": "Mirrorless",
        "sensor": "Full Frame",
        "resolution": "24.2 MP",
        "video": "4K",
        "mount": "Canon RF",
        "use": "Professional hybrid photography",
        "description": "Advanced full-frame camera."
    },
    {
        "name": "Nikon Z50",
        "brand": "Nikon",
        "type": "Mirrorless",
        "sensor": "APS-C",
        "resolution": "20.9 MP",
        "video": "4K",
        "mount": "Nikon Z DX",
        "use": "Travel and everyday photography",
        "description": "Compact mirrorless camera."
    },
    {
        "name": "Nikon Z6 III",
        "brand": "Nikon",
        "type": "Mirrorless",
        "sensor": "Full Frame",
        "resolution": "24.5 MP",
        "video": "6K",
        "mount": "Nikon Z",
        "use": "Advanced photography and video",
        "description": "Advanced full-frame hybrid camera."
    },
    {
        "name": "Fujifilm X-S20",
        "brand": "Fujifilm",
        "type": "Mirrorless",
        "sensor": "APS-C",
        "resolution": "26.1 MP",
        "video": "6.2K",
        "mount": "Fujifilm X",
        "use": "Travel and content creation",
        "description": "Hybrid camera with in-body stabilisation."
    },
    {
        "name": "Fujifilm X-T5",
        "brand": "Fujifilm",
        "type": "Mirrorless",
        "sensor": "APS-C",
        "resolution": "40.2 MP",
        "video": "6.2K",
        "mount": "Fujifilm X",
        "use": "High-resolution photography",
        "description": "High-resolution camera with classic controls."
    },
    {
        "name": "Nikon D7500",
        "brand": "Nikon",
        "type": "DSLR",
        "sensor": "APS-C",
        "resolution": "20.9 MP",
        "video": "4K",
        "mount": "Nikon F",
        "use": "Photography",
        "description": "DSLR camera with an optical viewfinder."
    }
]

# ---------- LENS DATABASE ----------

LENSES = [
    {
        "name": "Sony E 18-135mm",
        "brand": "Sony",
        "mount": "Sony E",
        "type": "Zoom",
        "aperture": "f/3.5-5.6"
    },
    {
        "name": "Sigma 30mm f/1.4 DC DN",
        "brand": "Sigma",
        "mount": "Sony E",
        "type": "Prime",
        "aperture": "f/1.4"
    },
    {
        "name": "Sony FE 24-105mm f/4 G OSS",
        "brand": "Sony",
        "mount": "Sony FE",
        "type": "Zoom",
        "aperture": "f/4"
    },
    {
        "name": "Canon RF-S 18-45mm",
        "brand": "Canon",
        "mount": "Canon RF-S",
        "type": "Zoom",
        "aperture": "f/4.5-6.3"
    },
    {
        "name": "Canon RF 50mm f/1.8",
        "brand": "Canon",
        "mount": "Canon RF",
        "type": "Prime",
        "aperture": "f/1.8"
    },
    {
        "name": "Nikon Z DX 16-50mm",
        "brand": "Nikon",
        "mount": "Nikon Z DX",
        "type": "Zoom",
        "aperture": "f/3.5-6.3"
    },
    {
        "name": "Nikkor Z 24-70mm f/4 S",
        "brand": "Nikon",
        "mount": "Nikon Z",
        "type": "Zoom",
        "aperture": "f/4"
    },
    {
        "name": "Fujifilm XF 18-55mm",
        "brand": "Fujifilm",
        "mount": "Fujifilm X",
        "type": "Zoom",
        "aperture": "f/2.8-4"
    },
    {
        "name": "Fujifilm XF 23mm f/2",
        "brand": "Fujifilm",
        "mount": "Fujifilm X",
        "type": "Prime",
        "aperture": "f/2"
    },
    {
        "name": "Nikon AF-S DX 35mm f/1.8G",
        "brand": "Nikon",
        "mount": "Nikon F",
        "type": "Prime",
        "aperture": "f/1.8"
    }
]

# ---------- SIDEBAR ----------

st.sidebar.title("📷 Camera & Lens AI")
st.sidebar.caption("Photography Intelligence")

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "Camera Explorer",
        "Camera Comparison",
        "Lens Finder",
        "AI Recommender",
        "Learning Centre",
        "About"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Version 3.0 | Prototype")

# ---------- DASHBOARD ----------

if page == "Dashboard":

    st.title("📷 Camera & Lens AI")
    st.subheader("Your photography and videography companion.")

    st.markdown(
        "Explore cameras, compare specifications, "
        "discover lenses and learn photography."
    )

    a, b, c = st.columns(3)

    a.metric("Camera Models", len(CAMERAS))
    b.metric("Lens Models", len(LENSES))
    c.metric("Brands", 5)

    st.divider()

    st.subheader("Explore the platform")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📸 Camera Explorer")
        st.write("Search cameras by brand, sensor and type.")

        st.info("⚖️ Camera Comparison")
        st.write("Compare important specifications.")

    with col2:
        st.info("🔭 Lens Finder")
        st.write("Find lenses by camera mount.")

        st.info("✨ AI Recommender")
        st.write("Get suggestions based on your needs.")

    st.success("Welcome to Camera & Lens AI!")

# ---------- CAMERA EXPLORER ----------

elif page == "Camera Explorer":

    st.title("📸 Camera Explorer")
    st.write("Explore the sample camera database.")

    brands = ["All"] + sorted(
        set(camera["brand"] for camera in CAMERAS)
    )

    selected_brand = st.selectbox("Select brand", brands)

    camera_type = st.selectbox(
        "Camera type",
        ["All", "Mirrorless", "DSLR"]
    )

    search = st.text_input("Search camera name")

    results = CAMERAS

    if selected_brand != "All":
        results = [
            c for c in results
            if c["brand"] == selected_brand
        ]

    if camera_type != "All":
        results = [
            c for c in results
            if c["type"] == camera_type
        ]

    if search:
        results = [
            c for c in results
            if search.lower() in c["name"].lower()
        ]

    st.write(f"Found {len(results)} cameras")

    for camera in results:
        with st.expander(camera["name"]):

            st.subheader(camera["name"])

            x, y = st.columns(2)

            with x:
                st.write("**Brand:**", camera["brand"])
                st.write("**Type:**", camera["type"])
                st.write("**Sensor:**", camera["sensor"])

            with y:
                st.write("**Resolution:**", camera["resolution"])
                st.write("**Video:**", camera["video"])
                st.write("**Mount:**", camera["mount"])

            st.write(camera["description"])
            st.caption("Intended use: " + camera["use"])

    if not results:
        st.warning("No cameras found.")

# ---------- CAMERA COMPARISON ----------

elif page == "Camera Comparison":

    st.title("⚖️ Camera Comparison")

    camera_names = [
        camera["name"] for camera in CAMERAS
    ]

    first = st.selectbox(
        "First camera",
        camera_names,
        index=0
    )

    second = st.selectbox(
        "Second camera",
        camera_names,
        index=1
    )

    c1 = next(c for c in CAMERAS if c["name"] == first)
    c2 = next(c for c in CAMERAS if c["name"] == second)

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader(c1["name"])

        st.write("Brand:", c1["brand"])
        st.write("Type:", c1["type"])
        st.write("Sensor:", c1["sensor"])
        st.write("Resolution:", c1["resolution"])
        st.write("Video:", c1["video"])
        st.write("Mount:", c1["mount"])

    with right:
        st.subheader(c2["name"])

        st.write("Brand:", c2["brand"])
        st.write("Type:", c2["type"])
        st.write("Sensor:", c2["sensor"])
        st.write("Resolution:", c2["resolution"])
        st.write("Video:", c2["video"])
        st.write("Mount:", c2["mount"])

    if c1["name"] == c2["name"]:
        st.info("You selected the same camera twice.")

# ---------- LENS FINDER ----------

elif page == "Lens Finder":

    st.title("🔭 Lens Finder")

    camera_names = [
        camera["name"] for camera in CAMERAS
    ]

    selected_camera = st.selectbox(
        "Choose your camera",
        camera_names
    )

    selected = next(
        c for c in CAMERAS
        if c["name"] == selected_camera
    )

    st.write("Camera mount:", selected["mount"])

    st.divider()

    st.subheader("Matching mount entries")

    matches = [
        lens for lens in LENSES
        if lens["mount"] == selected["mount"]
    ]

    if matches:
        for lens in matches:
            st.success(
                lens["name"] + " | " +
                lens["type"] + " | " +
                lens["aperture"]
            )
    else:
        st.warning("No matching sample lenses found.")

    st.caption(
        "Important: A matching mount name is only an initial "
        "filter. Check the manufacturer's compatibility details, "
        "autofocus support, sensor coverage and adapter requirements "
        "before buying a lens."
    )

# ---------- AI RECOMMENDER ----------

elif page == "AI Recommender":

    st.title("✨ Camera Recommendation Assistant")

    st.write("Tell us what you want to use your camera for.")

    purpose = st.selectbox(
        "Main purpose",
        [
            "Photography",
            "Videography",
            "Both photography and video",
            "Travel",
            "Vlogging",
            "Wildlife"
        ]
    )

    budget = st.selectbox(
        "Budget",
        [
            "Under ₹30,000",
            "₹30,000–₹60,000",
            "₹60,000–₹1,00,000",
            "₹1,00,000–₹2,00,000",
            "Above ₹2,00,000",
            "Any budget"
        ]
    )

    camera_type = st.selectbox(
        "Preferred camera type",
        ["Any", "Mirrorless", "DSLR"]
    )

    if st.button("Find my camera"):

        recommendations = CAMERAS

        if camera_type != "Any":
            recommendations = [
                c for c in recommendations
                if c["type"] == camera_type
            ]

        if purpose == "Photography":
            recommendations = [
                c for c in recommendations
                if "Photography" in c["use"]
                or "photography" in c["use"].lower()
            ]

        elif purpose == "Videography":
            recommendations = [
                c for c in recommendations
                if "video" in c["use"].lower()
            ]

        elif purpose == "Vlogging":
            recommendations = [
                c for c in recommendations
                if "creator" in c["use"].lower()
                or "vlogging" in c["use"].lower()
            ]

        elif purpose == "Wildlife":
            recommendations = [
                c for c in recommendations
                if c["sensor"] in ["APS-C", "Full Frame"]
            ]

        st.subheader("Your suggested cameras")

        if recommendations:
            for camera in recommendations[:5]:
                st.success(
                    camera["name"] + " — " +
                    camera["description"]
                )
        else:
            st.warning("No matching sample cameras.")

        st.info(
            "These are sample rule-based suggestions, "
            "not personalised AI predictions. "
            "Actual prices and availability are not checked."
        )

# ---------- LEARNING CENTRE ----------

elif page == "Learning Centre":

    st.title("📚 Photography Learning Centre")

    topic = st.selectbox(
        "Choose a topic",
        [
            "Aperture",
            "Shutter Speed",
            "ISO",
            "Focal Length",
            "DSLR vs Mirrorless",
            "Sensor Size",
            "Autofocus",
            "Video Resolution"
        ]
    )

    lessons = {
        "Aperture":
            "Aperture controls the amount of light entering "
            "the camera through the lens. It is measured in f-stops.",

        "Shutter Speed":
            "Shutter speed controls how long the camera sensor "
            "is exposed to light. It also affects motion blur.",

        "ISO":
            "ISO describes the sensor's light sensitivity setting. "
            "Higher ISO can brighten an image but may add noise.",

        "Focal Length":
            "Focal length, measured in millimetres, affects "
            "the angle of view and magnification.",

        "DSLR vs Mirrorless":
            "DSLR cameras use a mirror mechanism and optical "
            "viewfinder. Mirrorless cameras do not use that mirror.",

        "Sensor Size":
            "The sensor captures light to create an image. "
            "Common sizes include Full Frame and APS-C.",

        "Autofocus":
            "Autofocus automatically adjusts lens focus "
            "to make the subject sharp.",

        "Video Resolution":
            "Resolution describes the number of pixels in a video. "
            "Common formats include Full HD and 4K."
    }

    st.subheader(topic)
    st.write(lessons[topic])

    st.divider()

    st.subheader("Remember")

    st.write(
        "Good photography depends on light, composition, "
        "focus and understanding your camera."
    )

# ---------- ABOUT ----------

elif page == "About":

    st.title("About Camera & Lens AI")

    st.write("""
    Camera & Lens AI is a photography and videography
    research project.

    Its goal is to help people:

    - Explore cameras.
    - Compare camera specifications.
    - Learn about lenses.
    - Understand camera technology.
    - Discover photography techniques.
    - Find camera recommendations.

    This is Version 3.0, an early working prototype.
    """)

    st.warning(
        "The included camera and lens catalogue is sample data. "
        "It does not contain a complete live product database "
        "or current prices."
    )

    st.success("Built with Python and Streamlit.")

# ---------- FOOTER ----------

st.divider()

st.caption(
    "Camera & Lens AI | Version 3.0 | "
    "Photography • Videography • Camera Technology"
)
