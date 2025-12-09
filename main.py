# app.py
import streamlit as st
from urllib.parse import quote_plus, unquote_plus

# ---------------- Page config ----------------
st.set_page_config(page_title="Zidan's Portfolio", page_icon="✨", layout="wide")

# ---------------- Read page from query params ----------------
query_params = st.experimental_get_query_params()
initial_page = query_params.get("page", ["Home"])[0]

# ---------------- CSS & JS (no external JS, only safe HTML/CSS) ----------------
st.markdown(
    """
    <style>
    /* Basic */
    :root {
        --bg: #000;
        --card: #121212;
        --muted: #bdbdbd;
        --accent: #f8c471;
        --glass: rgba(255,255,255,0.03);
    }
    html, body, [data-testid="stAppViewContainer"] {
        background: var(--bg) !important;
        color: #fff;
        font-family: "Poppins", sans-serif;
    }

    /* Floating collapsible sidebar (D) */
    .floating-menu {
        position: fixed;
        left: 14px;
        top: 14px;
        z-index: 9999;
        font-family: 'Poppins', sans-serif;
    }
    /* hidden checkbox hack */
    .floating-menu input{
        display:none;
    }
    .menu-button {
        width: 52px;
        height: 52px;
        border-radius: 12px;
        background: linear-gradient(180deg, rgba(248,196,113,0.12), rgba(248,196,113,0.06));
        border: 1px solid rgba(248,196,113,0.15);
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        box-shadow: 0 8px 20px rgba(0,0,0,0.6);
        transition: transform 0.15s ease;
    }
    .menu-button:hover { transform: scale(1.04); }

    .menu-icon {
        font-size: 22px;
        color: var(--accent);
        line-height: 1;
    }

    /* panel */
    .menu-panel {
        position: fixed;
        left: 14px;
        top: 78px;
        width: 260px;
        max-height: 78vh;
        overflow-y: auto;
        background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
        border: 1px solid rgba(255,255,255,0.04);
        border-radius: 12px;
        padding: 12px;
        box-shadow: 0 12px 30px rgba(0,0,0,0.7);
        transform-origin: top left;
        opacity: 0;
        transform: scale(0.95);
        transition: all 0.18s ease;
        backdrop-filter: blur(6px);
    }

    /* show panel when checkbox checked */
    .floating-menu input:checked ~ .menu-panel {
        opacity: 1;
        transform: scale(1);
    }

    .menu-link {
        display: flex;
        gap: 12px;
        align-items: center;
        padding: 10px;
        border-radius: 8px;
        color: #fff;
        text-decoration: none;
        margin-bottom: 6px;
        transition: background 0.18s, transform 0.12s;
    }
    .menu-link:hover {
        background: rgba(248,196,113,0.06);
        transform: translateX(6px);
    }
    .menu-link .ico {
        width: 36px;
        height: 36px;
        border-radius: 8px;
        background: rgba(255,255,255,0.02);
        display:flex;
        align-items:center;
        justify-content:center;
        color: var(--accent);
        font-weight:700;
    }

    /* floating close hint (small) */
    .menu-hint {
        font-size: 12px;
        color: var(--muted);
        margin-top: 6px;
        text-align: center;
    }

    /* Card / Section */
    .section-box {
        background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
        border: 1px solid rgba(255,255,255,0.03);
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.6);
        transition: transform 0.18s ease, box-shadow 0.18s;
    }
    .section-box:hover {
        transform: translateY(-6px);
        box-shadow: 0 12px 30px rgba(0,0,0,0.7);
    }

    /* images */
    .responsive-img {
        width:100%;
        height:auto;
        border-radius: 10px;
        transition: transform 0.25s ease, box-shadow 0.25s;
    }
    .responsive-img:hover {
        transform: scale(1.03);
        box-shadow: 0 12px 30px rgba(0,0,0,0.6);
    }

    /* headings accent */
    .heading {
        color: var(--accent);
        margin-bottom: 10px;
    }

    /* fade-in */
    .fade-in {
        animation: fadeIn 0.9s ease both;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(8px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* timeline tweak */
    .timeline .content { padding: 16px; border-radius: 10px; }

    /* responsive typography */
    @media (max-width: 760px) {
        .menu-panel { width: 86vw; left: 6px; top: 72px; }
        .menu-button { width: 50px; height: 50px; }
    }

    /* small screen spacing improvements */
    @media (max-width: 420px) {
        .responsive-img { border-radius: 8px; }
        .section-box { padding: 14px; }
    }

    /* progress bar color */
    .stProgress > div > div > div > div {
        background-color: #00bcd4 !important;
    }

    /* minimal link color */
    a { color: var(--accent); text-decoration: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------- Floating collapsible sidebar HTML ----------------
# Links use query params like ?page=About%20Me so clicking reloads with page selection.
floating_menu_html = f"""
<div class="floating-menu">
  <input id="menu-toggle" type="checkbox" />
  <label for="menu-toggle" class="menu-button" title="Open menu">
    <div class="menu-icon">☰</div>
  </label>

  <div class="menu-panel">
    <a class="menu-link" href="?page={quote_plus('Home')}">
      <div class="ico">🏠</div><div>Home</div>
    </a>
    <a class="menu-link" href="?page={quote_plus('About Me')}">
      <div class="ico">👤</div><div>About Me</div>
    </a>
    <a class="menu-link" href="?page={quote_plus('Projects')}">
      <div class="ico">📐</div><div>Projects</div>
    </a>
    <a class="menu-link" href="?page={quote_plus('Skills')}">
      <div class="ico">⚙️</div><div>Skills</div>
    </a>
    <a class="menu-link" href="?page={quote_plus('Activities')}">
      <div class="ico">🎯</div><div>Activities</div>
    </a>
    <a class="menu-link" href="?page={quote_plus('Sports')}">
      <div class="ico">🏐</div><div>Sports</div>
    </a>
    <a class="menu-link" href="?page={quote_plus('Timeline')}">
      <div class="ico">⏳</div><div>Timeline</div>
    </a>
    <a class="menu-link" href="?page={quote_plus('Contact')}">
      <div class="ico">📞</div><div>Contact</div>
    </a>

    <div class="menu-hint">Tap an item to open (menu stays open on some browsers)</div>
  </div>
</div>
"""
st.markdown(floating_menu_html, unsafe_allow_html=True)

# ---------------- Left sidebar (functional) for accessible navigation ----------------
st.sidebar.title("📌 Navigation")
# Build radio with pages list
pages = ["Home", "About Me", "Projects", "Skills", "Activities", "Sports", "Timeline", "Contact"]

# Determine current page: priority - query param, then sidebar state
# Use initial_page from query params when available
# Provide default selection if nothing
if initial_page not in pages:
    current_selection = st.sidebar.radio("Go to", pages, index=0)
else:
    # if query param exists, try to set radio to that
    try:
        idx = pages.index(initial_page)
    except ValueError:
        idx = 0
    current_selection = st.sidebar.radio("Go to", pages, index=idx)

# When user changes the radio, update URL to reflect page (keeps floating menu & links consistent)
if current_selection:
    st.experimental_set_query_params(page=current_selection)

st.sidebar.markdown("---")
st.sidebar.write("© 2024 Muntasir Raihan Zidan")

# ---------------- Helper: section rendering ----------------
def render_header():
    st.image("n.png", width=120)
    st.markdown('<h1 class="heading fade-in">Hi, I\'m Muntasir Raihan Zidan</h1>', unsafe_allow_html=True)
    st.write("Fourth-year Student, Civil & Environmental Engineering — Islamic University of Technology (IUT)")
    st.write("President — ACI IUT Student Chapter | President — Lakshmipur Math Club | Captain — IUT CEE Volleyball Team")
    st.markdown("---")

# ----------------- Page content based on selection ----------------
page = current_selection

# HOME
if page == "Home":
    render_header()
    st.markdown(
        """
        <div class="section-box fade-in">
            <h2 class="heading">Welcome</h2>
            <p>Hello! I'm a fourth-year CEE student specializing in structural engineering. This portfolio highlights my projects, leadership roles, sports achievements, and extracurricular work. Use the floating menu (top-left) or the sidebar to navigate.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ABOUT
elif page == "About Me":
    render_header()
    st.markdown(
        """
        <div class="section-box fade-in">
            <h2 class="heading">About Me</h2>
            <p>I am a <strong>fourth-year</strong> student at the Islamic University of Technology (IUT), focusing on Structural Engineering.</p>
            <p><strong>Leadership & Roles</strong></p>
            <ul>
              <li>President — ACI IUT Student Chapter</li>
              <li>President — Lakshmipur Math Club</li>
              <li>Captain — IUT CEE Volleyball Team</li>
            </ul>
            <p><strong>Technical Skills:</strong> AutoCAD, SUMO, ETABS (learning), Abaqus (learning), MS Word, Excel, PowerPoint. Interested in sustainable structures, material innovations, and simulation-based design.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# PROJECTS
elif page == "Projects":
    render_header()
    st.markdown('<h2 class="heading fade-in">Projects</h2>', unsafe_allow_html=True)
    col1, col2 = st.columns([1, 1])
    with col1:
        st.image("Floorplan.png", use_column_width=True, caption="AutoCAD Building Plan", output_format="auto")
        st.markdown('<div class="section-box fade-in"><strong>Building Plan (AutoCAD)</strong><br>Designed full floorplans, sections, and elevations.</div>', unsafe_allow_html=True)
    with col2:
        st.image("slab reinforcement.png", use_column_width=True, caption="RCC Slab & Beam Design", output_format="auto")
        st.markdown('<div class="section-box fade-in"><strong>RCC Slab & Beam Design</strong><br>Detailed modeling and reinforcement design in AutoCAD and manual calculations.</div>', unsafe_allow_html=True)

# SKILLS
elif page == "Skills":
    render_header()
    st.markdown('<h2 class="heading fade-in">Skills & Expertise</h2>', unsafe_allow_html=True)
    skills = {
        "AutoCAD": 0.60,
        "Abaqus": 0.40,
        "SUMO": 0.70,
        "MS Word": 0.85,
        "MS Excel": 0.80,
        "MS PowerPoint": 0.75
    }
    for skill, level in skills.items():
        st.markdown(f"<div class='section-box'><strong>{skill} — {int(level*100)}%</strong></div>", unsafe_allow_html=True)
        st.progress(level)

# ACTIVITIES
elif page == "Activities":
    render_header()
    st.markdown('<h2 class="heading fade-in">Extracurricular Activities</h2>', unsafe_allow_html=True)
    st.image("Math club.jpg", use_column_width=True)
    st.markdown("<div class='section-box fade-in'><strong>Lakshmipur Math Club — President</strong><br>Leading Olympiads, Rubik's Cube competitions, and seminars reaching 1000+ students.</div>", unsafe_allow_html=True)
    st.image("aci.jpg", use_column_width=True)
    st.markdown("<div class='section-box fade-in'><strong>ACI IUT Student Chapter — President</strong><br>Organizing workshops, quizzes, and international expert sessions on concrete & structural practice.</div>", unsafe_allow_html=True)

# SPORTS
elif page == "Sports":
    render_header()
    st.markdown('<h2 class="heading fade-in">Sports & Achievements</h2>', unsafe_allow_html=True)
    col1, col2 = st.columns([1,1])
    with col1:
        st.image("Volleyball.jpeg", use_column_width=True)
        st.markdown("<div class='section-box fade-in'><strong>Volleyball — Captain</strong><br>Captain of the IUT CEE Volleyball Team; led training, strategy, and tournament wins.</div>", unsafe_allow_html=True)
    with col2:
        st.image("Basketball.jpeg", use_column_width=True)
        st.markdown("<div class='section-box fade-in'><strong>Basketball</strong><br>Member of the CEE Basketball Team; active competitor in inter-department events.</div>", unsafe_allow_html=True)

# TIMELINE
elif page == "Timeline":
    render_header()
    st.markdown('<h2 class="heading fade-in">My Journey — Timeline</h2>', unsafe_allow_html=True)

    timeline_css_html = """
    <style>
    .timeline {
      position: relative;
      max-width: 900px;
      margin: 20px auto;
      padding: 10px 0;
    }
    .timeline::after {
      content: '';
      position: absolute;
      width: 6px;
      background-color: #f8c471;
      top: 0;
      bottom: 0;
      left: 50%;
      transform: translateX(-50%);
      border-radius: 6px;
    }
    .container-t {
      padding: 12px 40px;
      position: relative;
      width: 50%;
    }
    .left { left: 0; }
    .right { left: 50%; }
    .container-t .content {
      padding: 16px;
      background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
      border-radius: 12px;
      border: 1px solid rgba(255,255,255,0.03);
      box-shadow: 0 8px 26px rgba(0,0,0,0.6);
      transition: transform 0.18s ease, box-shadow 0.18s;
    }
    .container-t .content:hover {
      transform: scale(1.02);
      box-shadow: 0 12px 34px rgba(0,0,0,0.7);
    }
    .container-t::after {
      content: '';
      position: absolute;
      width: 18px;
      height: 18px;
      right: -9px;
      background-color: #f8c471;
      border-radius: 50%;
      top: 18px;
      border: 3px solid #000;
    }
    .right::after { left: -9px; }
    @media screen and (max-width: 700px) {
      .timeline::after { left: 20px; }
      .container-t { width: 100%; padding-left: 60px; padding-right: 25px; }
      .right { left: 0%; }
      .container-t::after { left: 18px; }
    }
    </style>
    """
    st.markdown(timeline_css_html, unsafe_allow_html=True)

    timeline_html = """
    <div class="timeline">
      <div class="container-t left">
        <div class="content">
          <h3>🎓 Fourth-Year Student – IUT CEE</h3>
          <p>Specializing in Structural Engineering with a focus on sustainable materials and numerical modeling.</p>
        </div>
      </div>

      <div class="container-t right">
        <div class="content">
          <h3>🏆 President – ACI IUT Student Chapter</h3>
          <p>Leading workshops, seminars, and industry collaborations for concrete technology and structural engineering.</p>
        </div>
      </div>

      <div class="container-t left">
        <div class="content">
          <h3>📚 President – Lakshmipur Math Club</h3>
          <p>Organizing math Olympiads, Rubik's Cube events and educational outreach to 1000+ students.</p>
        </div>
      </div>

      <div class="container-t right">
        <div class="content">
          <h3>🏐 Captain – IUT CEE Volleyball Team</h3>
          <p>Team leadership, strategy, and competitive results across inter-department tournaments.</p>
        </div>
      </div>

      <div class="container-t left">
        <div class="content">
          <h3>📐 Projects & Research</h3>
          <p>AutoCAD building designs, RCC slab & beam design, and SUMO transportation simulations.</p>
        </div>
      </div>
    </div>
    """
    st.markdown(timeline_html, unsafe_allow_html=True)

# CONTACT
elif page == "Contact":
    render_header()
    st.markdown('<h2 class="heading fade-in">Contact</h2>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.markdown("[📘 Facebook](https://www.facebook.com/muntasir.raihan.7)")
    c2.markdown("[📞 Phone](tel:+8801856491451)")
    c3.markdown("[💼 LinkedIn](https://www.linkedin.com/in/muntasir-raihan-zidan-882346206)")
    st.markdown("<div class='section-box'>Prefer email? Reach me at <strong>raihanmuntasir00@gmail.com</strong> (kept in profile).</div>", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown('<div style="text-align:center; color: #9e9e9e;">© 2024 Muntasir Raihan Zidan — Built with Streamlit</div>', unsafe_allow_html=True)
