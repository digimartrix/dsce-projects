import os
import streamlit as st
import requests
import json
from dotenv import load_dotenv

# ========== PAGE CONFIG (Dark Mode by Default) ==========
st.set_page_config(
    page_title="Pathfinder AI",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ========== DARK OPS ULTRA CSS ==========
st.markdown("""
<style>
    /* VARIABLES (Dark Ops Theme) */
    :root {
        --bg-color: #0e0e0e; /* Even darker for contrast */
        --sidebar-bg: #161616;
        --card-bg: #1e1e1e;
        --text-color: #ededed;
        --text-sub: #a0a0a0;
        --accent-grad: linear-gradient(90deg, #00C9FF 0%, #92FE9D 100%); /* Cyan Neon */
        --border-color: #333;
    }

    /* GLOBAL RESET */
    .stApp {
        background-color: var(--bg-color);
        color: var(--text-color);
    }
    
    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background-color: var(--sidebar-bg);
        border-right: 1px solid var(--border-color);
    }
    
    /* HIDE STREAMLIT CHROME */
    #MainMenu, footer, header {visibility: hidden;}

    /* INPUT FIELD (Chat Input) */
    .stChatInputContainer {
        background-color: transparent !important;
        padding-bottom: 20px;
    }

    /* TYPOGRAPHY */
    h1, h2, h3 {
        color: var(--text-color) !important;
        font-family: 'Inter', sans-serif;
    }
    
    /* HERO TITLE (Centered View) */
    .hero-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        height: 70vh; /* Taller hero */
        text-align: center;
        animation: fadeIn 1.2s ease-out;
    }
    
    .hero-logo-img {
        width: 120px;
        margin-bottom: 24px;
        filter: drop-shadow(0 0 20px rgba(0, 201, 255, 0.3));
    }
    
    .hero-title {
        font-size: 3.5rem;
        font-weight: 700;
        margin-bottom: 1px;
        background: -webkit-linear-gradient(0deg, #fff, #999);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -1px;
    }
    
    .hero-subtitle {
        font-size: 1.2rem;
        color: var(--text-sub);
        margin-bottom: 40px;
        font-weight: 300;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* CHIPS (Glassmorphism) */
    .stButton button {
        background: rgba(255, 255, 255, 0.05) !important;
        color: #ddd !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 50px !important; /* Pill shape */
        padding: 10px 24px !important;
        font-size: 14px !important;
        transition: all 0.3s ease !important;
        backdrop-filter: blur(10px);
    }
    
    .stButton button:hover {
        background: rgba(255, 255, 255, 0.1) !important;
        border-color: #00C9FF !important;
        color: #fff !important;
        box-shadow: 0 0 15px rgba(0, 201, 255, 0.2);
        transform: translateY(-2px);
    }

    /* ANIMATIONS & HERO */
    @keyframes float {
        0% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-10px) rotate(1deg); }
        100% { transform: translateY(0px) rotate(0deg); }
    }
    
    .hero-container {
        margin-top: 10vh; /* Vertical Centering Hack */
    }

    /* EXECUTIVE CARDS */
    .career-card {
        background: linear-gradient(145deg, #1a1a1a, #222);
        border-radius: 16px;
        padding: 24px;
        margin-top: 20px;
        border: 1px solid rgba(255,255,255,0.05);
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        transition: transform 0.2s;
    }
    .career-card:hover {
        transform: translateY(-2px);
        border-color: rgba(255,255,255,0.1);
    }
    
    .card-title {
        color: #fff;
        font-family: 'Inter', sans-serif;
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    .card-body {
        color: #ccc;
        font-size: 0.95rem;
        line-height: 1.6;
        margin-bottom: 16px;
        border-left: 2px solid #333;
        padding-left: 15px;
    }
    
    .card-link a {
        display: inline-block;
        margin-top: 5px;
        color: #888;
        font-size: 0.85rem;
        text-decoration: none;
        border: 1px solid #444;
        padding: 6px 12px;
        border-radius: 20px;
        transition: all 0.2s;
    }
    .card-link a:hover {
        color: #fff;
        border-color: #666;
        background: rgba(255,255,255,0.05);
    }

</style>
""", unsafe_allow_html=True)

# ========== SETUP ==========
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY") or st.secrets.get("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("🔑 API Key missing. Please set GROQ_API_KEY.")
    st.stop()

API_URL = "https://api.groq.com/openai/v1/chat/completions"
LOGO_URL = "assets/logo.png"

# ========== SESSION MANAGEMENT ==========
if "messages" not in st.session_state:
    st.session_state.messages = []
if "saved_careers" not in st.session_state:
    st.session_state.saved_careers = []

# Function to reset
def reset_chat():
    st.session_state.messages = []
    st.rerun()

# Sidebar
with st.sidebar:
    st.markdown("### Pathfinder AI 🧭")
    
    # NAVIGATION
    if st.session_state.messages:
        if st.button("↩ Return to Home", use_container_width=True):
            reset_chat()
            
    # SAVED ITEMS
    st.markdown("---")
    st.markdown("#### ❤️ Saved Paths")
    if not st.session_state.saved_careers:
        st.caption("No careers saved yet.")
    else:
        for item in st.session_state.saved_careers:
            st.markdown(f"- **{item}**")

    st.markdown("---")

    st.caption("Powered by **Groq + Llama 3**")
    st.markdown("<div style='position: fixed; bottom: 20px; color: #444; font-size: 12px;'>v3.1 Ultra</div>", unsafe_allow_html=True)



# ========== LOGIC ==========
def get_pathfinder_response(query):
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
    
    prompt = f"""
    You are an Elite Career Strategist.
    Analyze the user's profile: "{query}"

    Return strict JSON:
    {{
        "analysis": "A clear, 2-3 sentence conversational explanation of why you are recommending these specific paths based on their input. Speak directly to the user (e.g., 'Since you enjoy X, I selected Y...').",
        "careers": [
            {{
                "title": "Role Title",
                "reason": "Strategic rationale linking to market trends.",
                "salary": "Salary Range",
                "link": "https://www.google.com/search?q=career+resources+for+Role+Title"
            }}
        ]
    }}
    Provide exactly 3 distinct, high-value options.
    """
    
    data = {
        "model": "llama-3.3-70b-versatile",
        "messages": [{"role": "user", "content": prompt}],
        "response_format": {"type": "json_object"},
        "temperature": 0.7
    }
    
    try:
        res = requests.post(API_URL, headers=headers, json=data)
        if res.status_code == 200:
            content = res.json()["choices"][0]["message"]["content"]
            try:
                return json.loads(content)
            except json.JSONDecodeError:
                # Fallback: Return raw text wrapped in our structure
                return {"intro": content, "careers": []}
        else:
            return {"intro": f"⚠️ API Error {res.status_code}: {res.text}", "careers": []}
    except Exception as e:
        return {"intro": f"⚠️ Connection Error: {str(e)}", "careers": []}
    
    return {"intro": "⚠️ Unknown Error", "careers": []}

# ========== UTILS ==========
import base64

def get_base64_logo():
    path = "assets/logo.png"
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except:
        return ""

LOGO_B64 = get_base64_logo()

# ========== UI (HERO VIEW) ==========
# ========== UI RENDER ==========

# 1. TOP CONTROL BAR (Global)
with st.container():
    h_col1, h_col2 = st.columns([8, 2]) # Adjusted ratio for simple right-align
    
    # h_col1: BRANDING
    with h_col1:
        st.markdown("""
        <div style="font-family:'Inter',sans-serif; font-weight:700; font-size:1.1rem; color:#fff; padding-top:10px; display:flex; align-items:center; gap:10px;">
            <span style="font-size:1.2rem;">🧭</span> Pathfinder
        </div>
        """, unsafe_allow_html=True)
        
    # h_col2: GLOBAL ACTIONS
    with h_col2:
        # Show "Home/Reset" button if we are deep in chat
        if st.session_state.messages:
             if st.button("↩ Home", key="global_home", use_container_width=True):
                 reset_chat()
        else:
             if st.button("⚙️", key="global_settings", help="Settings"):
                 st.toast("Settings coming soon!", icon="⚙️")

# 2. HERO SECTION (Only if no messages)
if not st.session_state.messages:

    # 2. HERO SECTION (Unified & Centered)
    # Removing logo image entirely for clean, perfect text alignment.
    
    st.markdown(f"""
    <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; margin-top: 15vh; margin-bottom: 30px; text-align: center;">
        <div class="hero-title" style="margin-top: 10px; font-size: 3.5rem;">Pathfinder AI</div>
        <div class="hero-subtitle" style="font-size: 1.2rem; color: #aaa;">Navigate your professional future with precision.</div>
    </div>
    """, unsafe_allow_html=True)
    
    # UX Context Label
    st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 20px;">
        START YOUR JOURNEY
    </div>
    """, unsafe_allow_html=True)
    
    # SHARED HANDLER FOR CLICKS
    def handle_click(user_text):
        # 1. Append User Message
        st.session_state.messages.append({"role": "user", "content": user_text})
        
        # 2. Generate AI Response IMMEDIATELY
        with st.spinner("Analyzing career vectors..."):
            response_content = get_pathfinder_response(user_text)
            
        # 3. Append AI Message (safeguard against None)
        if response_content:
            st.session_state.messages.append({"role": "assistant", "content": response_content})
        else:
            st.session_state.messages.append({"role": "assistant", "content": {"intro": "⚠️ Connection error. Please try again.", "careers": []}})
            
        st.rerun()

    # CHIPS ROW (Center aligned)
    c_spacer_l, c1, c2, c3, c_spacer_r = st.columns([1, 2, 2, 2, 1])
    
    if c1.button("💻 Tech & Code", use_container_width=True):
        handle_click("I want a career in Technology.")
        
    if c2.button("🎨 Creative Design", use_container_width=True):
        handle_click("I want a career in Creative Design.")
        
    if c3.button("📈 Business Strategy", use_container_width=True):
        handle_click("I want a career in Business.")

# 2. CHAT HISTORY RENDER
for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.write(msg["content"])
    else:
        with st.chat_message("assistant"):
            try:
                # Expecting new dict structure
                content = msg["content"]
                if isinstance(content, str):
                    # Try parsing if it's a string (legacy compat)
                    try:
                        data = json.loads(content)
                    except:
                        st.write(content)
                        continue
                else:
                    data = content
                
                # 1. Conversational Analysis (The "Why")
                if "analysis" in data:
                    st.markdown(f"#### 💡 Strategic Analysis")
                    st.write(data["analysis"])
                elif "intro" in data:
                    st.write(data["intro"])
                
                # 2. The Cards (The "What")
                # 2. The Cards (The "What")
                if "careers" in data:
                    st.markdown("### 🚀 Recommended Paths")
                    cols = st.columns(3) # Grid layout
                    for i, career in enumerate(data["careers"]):
                        with cols[i % 3]: # distribute
                            st.markdown(f"""
                            <div class="career-card">
                                <div class="card-title">{career['title']}</div>
                                <div class="card-body">{career['reason']}</div>
                                <div style="color: #4facfe; font-weight: bold; font-size: 0.9rem; margin-bottom: 10px;">💰 {career['salary']}</div>
                                <div class="card-link"><a href="{career['link']}" target="_blank">View Resources ↗</a></div>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # SAVE FEATURE
                            hash_key = hash(str(career['title'])) # Simple unique key
                            if st.button(f"❤️ Save", key=f"s_{i}_{hash_key}"):
                                if career['title'] not in st.session_state.saved_careers:
                                    st.session_state.saved_careers.append(career['title'])
                                    st.toast(f"Saved {career['title']}!", icon="✅")
                                    st.rerun()
                                else:
                                    st.toast("Already saved.", icon="ℹ️")
            except Exception as e:
                st.error("Error rendering response.")


# 3. CHAT INPUT (Bottom Fixed)
if prompt := st.chat_input("Ask Pathfinder..."):
    # Add User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Needs rerun to render user message in history loop immediately? 
    # Streamlit chat_input reruns automatically.
    
    # We manually render the user message once here so it feels instant before the spinner?
    # Streamlit reruns the whole script, so the loop above will catch it.
    
    # However, to show the spinner *after* the user message appears in the loop:
    # We simply process normally.
    st.rerun()

# 4. PROCESS LAST MESSAGE IF ASSISTANT hasn't replied
if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
    last_prompt = st.session_state.messages[-1]["content"]
    with st.chat_message("assistant"):
        with st.spinner("Analyzing career vectors..."):
            response_data = get_pathfinder_response(last_prompt)
            
            if response_data:
                st.session_state.messages.append({"role": "assistant", "content": response_data})
                st.rerun() # Rerun to show the result in the loop
            else:
                st.error("Connection failed.")
