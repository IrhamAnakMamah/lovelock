import streamlit as st

def show_love_animation():
    """Tampilkan animasi love/hati"""
    st.markdown("""
        <style>
        @keyframes heartbeat {
            0%, 100% { transform: scale(1); }
            25% { transform: scale(1.3); }
            50% { transform: scale(1.1); }
            75% { transform: scale(1.3); }
        }
        @keyframes float {
            0%, 100% { transform: translateY(0px) rotate(0deg); }
            50% { transform: translateY(-20px) rotate(10deg); }
        }
        @keyframes fadeIn {
            0% { opacity: 0; transform: scale(0.5); }
            100% { opacity: 1; transform: scale(1); }
        }
        .love-container {
            text-align: center;
            padding: 40px;
            background: linear-gradient(135deg, #ff6b9d 0%, #ff8fab 50%, #ffa8ba 100%);
            border-radius: 25px;
            margin: 30px 0;
            box-shadow: 0 10px 40px rgba(255, 107, 157, 0.4);
            animation: fadeIn 0.8s ease-out;
        }
        .heart {
            font-size: 70px;
            animation: heartbeat 1.5s ease-in-out infinite;
            display: inline-block;
            margin: 15px;
            filter: drop-shadow(0 8px 16px rgba(0,0,0,0.2));
        }
        .love-text {
            color: white;
            font-size: 36px;
            font-weight: 700;
            text-shadow: 3px 3px 6px rgba(0,0,0,0.3);
            animation: float 3s ease-in-out infinite;
            margin: 20px 0;
            font-family: 'Poppins', sans-serif;
        }
        .sparkle {
            animation: sparkle 1.5s ease-in-out infinite;
        }
        @keyframes sparkle {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.4; transform: scale(0.9); }
        }
        </style>
        <div class="love-container">
            <div class="heart">💕</div>
            <div class="heart">💖</div>
            <div class="heart">💗</div>
            <div class="love-text sparkle">✨ Pesan Cinta Terbuka! ✨</div>
            <div class="heart">💝</div>
            <div class="heart">💞</div>
            <div class="heart">💓</div>
        </div>
    """, unsafe_allow_html=True)

# ==================== CUSTOM CSS TEMA ROMANTIS ====================
def load_custom_css():
    """Load CSS tema romantis"""
    st.markdown("""
        <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
        
        /* Global styling */
        * {
            font-family: 'Poppins', sans-serif;
        }
        
        /* Background gradient romantis yang lembut */
        .stApp {
            background: linear-gradient(135deg, #ffffff 0%, #fff9fb 50%, #fff5f8 100%);
        }
        
        /* Sidebar styling dengan warna pink solid */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #ff2255 0%, #ff3366 50%, #ff4477 100%) !important;
            box-shadow: 4px 0 20px rgba(255, 34, 85, 0.3);
        }
        
        /* Force semua teks di sidebar jadi putih */
        [data-testid="stSidebar"],
        [data-testid="stSidebar"] *,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] span,
        [data-testid="stSidebar"] div,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] li {
            color: #ffffff !important;
            text-shadow: 1px 1px 3px rgba(0,0,0,0.4);
        }
        
        /* Sidebar metrics dengan background gelap */
        [data-testid="stSidebar"] [data-testid="stMetric"] {
            background-color: rgba(0, 0, 0, 0.15) !important;
            padding: 10px;
            border-radius: 10px;
        }
        
        [data-testid="stSidebar"] [data-testid="stMetricValue"],
        [data-testid="stSidebar"] [data-testid="stMetricLabel"] {
            color: #ffffff !important;
            text-shadow: 1px 1px 3px rgba(0,0,0,0.4);
        }
        
        /* Button styling yang konsisten - PUTIH dengan text GELAP */
        .stButton>button {
            background: #ffffff !important;
            color: #cc0044 !important;
            border: 3px solid #ff3366 !important;
            border-radius: 25px !important;
            padding: 12px 30px !important;
            font-weight: 700 !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(255, 51, 102, 0.3) !important;
            text-transform: none !important;
        }
        
        .stButton>button:hover {
            background: linear-gradient(135deg, #ff3366 0%, #ff5577 100%) !important;
            color: #ffffff !important;
            border-color: #ff3366 !important;
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(255, 51, 102, 0.5) !important;
        }
        
        /* Sidebar button - PUTIH dengan text merah */
        [data-testid="stSidebar"] .stButton>button {
            background: #ffffff !important;
            color: #ff2255 !important;
            border: 3px solid #ffffff !important;
            font-weight: 700 !important;
            text-shadow: none !important;
        }
        
        [data-testid="stSidebar"] .stButton>button:hover {
            background: rgba(255, 255, 255, 0.9) !important;
            color: #cc0044 !important;
            transform: translateY(-2px) !important;
        }
        
        /* Success message box dengan background SOLID */
        .success-love {
            background: linear-gradient(135deg, #ff3366 0%, #ff5577 100%);
            padding: 25px;
            border-radius: 20px;
            color: #ffffff;
            text-align: center;
            font-size: 18px;
            font-weight: 700;
            margin: 15px 0;
            box-shadow: 0 8px 25px rgba(255, 51, 102, 0.4);
            text-shadow: 1px 1px 3px rgba(0,0,0,0.3);
        }
        
        /* Text input styling - PUTIH dengan border GELAP */
        .stTextInput>div>div>input {
            border-radius: 15px !important;
            border: 3px solid #ff3366 !important;
            background-color: #ffffff !important;
            color: #000000 !important;
            transition: all 0.3s ease !important;
            padding: 12px 16px !important;
            font-weight: 500 !important;
        }
        
        .stTextInput>div>div>input:focus {
            border-color: #cc0044 !important;
            box-shadow: 0 0 0 4px rgba(204, 0, 68, 0.15) !important;
            background-color: #ffffff !important;
        }
        
        /* Password input container - hilangkan background hitam */
        .stTextInput>div {
            background-color: transparent !important;
        }
        
        .stTextInput>div>div {
            background-color: transparent !important;
        }
        
        /* Password eye icon container */
        .stTextInput button {
            background-color: #ff3366 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 0 12px 12px 0 !important;
            padding: 8px 12px !important;
            margin: 0 !important;
            height: 100% !important;
        }
        
        .stTextInput button:hover {
            background-color: #cc0044 !important;
        }
        
        /* Text input labels - MERAH GELAP */
        .stTextInput>label,
        .stTextArea>label {
            color: #cc0044 !important;
            font-weight: 700 !important;
            font-size: 15px !important;
            text-shadow: none !important;
            margin-bottom: 8px !important;
        }
        
        /* Text area styling - PUTIH dengan border GELAP */
        .stTextArea>div>div>textarea {
            border-radius: 15px !important;
            border: 3px solid #ff3366 !important;
            background-color: #ffffff !important;
            color: #000000 !important;
            transition: all 0.3s ease !important;
            padding: 12px 16px !important;
            font-weight: 500 !important;
        }
        
        .stTextArea>div>div>textarea:focus {
            border-color: #cc0044 !important;
            box-shadow: 0 0 0 4px rgba(204, 0, 68, 0.15) !important;
            background-color: #ffffff !important;
        }
        
        .stTextArea>div {
            background-color: transparent !important;
        }
        
        .stTextArea>div>div {
            background-color: transparent !important;
        }
        
        /* Headers dengan warna MERAH GELAP untuk kontras tinggi */
        h1 {
            color: #cc0044 !important;
            font-weight: 700 !important;
            text-shadow: none !important;
        }
        
        h2 {
            color: #dd1155 !important;
            font-weight: 700 !important;
            text-shadow: none !important;
        }
        
        h3 {
            color: #ff2255 !important;
            font-weight: 700 !important;
            text-shadow: none !important;
        }
        
        h4 {
            color: #cc0044 !important;
            font-weight: 600 !important;
        }
        
        /* Tabs styling dengan background PUTIH */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background-color: transparent;
        }
        
        .stTabs [data-baseweb="tab"] {
            background-color: #ffffff;
            border-radius: 15px 15px 0 0;
            color: #cc0044;
            font-weight: 700;
            padding: 14px 28px;
            border: 3px solid #ffb3c6;
        }
        
        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #ff3366 0%, #ff5577 100%);
            color: #ffffff !important;
            border: 3px solid #ff3366;
            text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
        }
        
        /* File uploader dengan border MERAH */
        [data-testid="stFileUploader"] {
            background-color: #ffffff;
            border-radius: 15px;
            border: 3px dashed #ff3366;
            padding: 20px;
        }

        /* 2. MEMBUAT KOTAK GELAP UNTUK FILE YANG DIUPLOAD */
        /* Ini menargetkan list item file agar backgroundnya hitam */
        [data-testid="stFileUploader"] ul li {
            background-color: #262730 !important; /* Warna gelap (Dark Charcoal) */
            border-radius: 10px !important;       /* Sudut melengkung */
            padding: 10px 15px !important;        /* Jarak dalam */
            margin-top: 10px !important;          /* Jarak dari kotak atas */
            border: 1px solid #4a4a4a !important; /* Sedikit border abu */
        }

        /* 3. Memastikan Teks Nama File & Ukuran Tetap PUTIH */
        [data-testid="stFileUploader"] ul li div,
        [data-testid="stFileUploader"] ul li span,
        [data-testid="stFileUploader"] ul li small {
            color: #ffffff !important;
        }

        /* 4. Mengatur warna Ikon (File & Tanda Silang X) jadi Pink */
        [data-testid="stFileUploader"] svg {
            fill: #ff3366 !important;
        }
        
        /* 5. Memastikan border section tetap pink */
        [data-testid="stFileUploader"] section {
            border-color: #ff3366 !important;
        }
        
        /* Info boxes dengan background PUTIH dan border MERAH */
        .stAlert {
            background-color: #ffffff !important;
            border-radius: 15px !important;
            border: 3px solid #ff3366 !important;
            color: #000000 !important;
        }
        
        .stInfo {
            background-color: #e6f7ff !important;
            border-left: 5px solid #1890ff !important;
        }
        
        /* Expander dengan background PUTIH */
        .streamlit-expanderHeader {
            background-color: #ffffff !important;
            border-radius: 15px !important;
            border: 3px solid #ff3366 !important;
            font-weight: 700 !important;
            color: #cc0044 !important;
        }
        
        .streamlit-expanderHeader:hover {
            border-color: #cc0044 !important;
            background-color: #fff5f8 !important;
        }
        
        /* Metric styling dengan warna MERAH GELAP */
        [data-testid="stMetricValue"] {
            color: #cc0044 !important;
            font-weight: 700 !important;
        }
        
        [data-testid="stMetricLabel"] {
            color: #ff2255 !important;
            font-weight: 700 !important;
        }
        
        /* Love decoration animation */
        .love-decoration {
            text-align: center;
            font-size: 40px;
            margin: 20px 0;
            animation: bounce 2s ease-in-out infinite;
            filter: drop-shadow(0 4px 8px rgba(255, 51, 102, 0.4));
        }
        
        @keyframes bounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-10px); }
        }
        
        /* Download button - PUTIH dengan text MERAH */
        .stDownloadButton>button {
            background: #ffffff !important;
            color: #cc0044 !important;
            border: 3px solid #ff3366 !important;
            border-radius: 25px !important;
            padding: 12px 30px !important;
            font-weight: 700 !important;
            box-shadow: 0 4px 15px rgba(255, 51, 102, 0.3) !important;
        }
        
        .stDownloadButton>button:hover {
            background: linear-gradient(135deg, #ff3366 0%, #ff5577 100%) !important;
            color: #ffffff !important;
            border-color: #ff3366 !important;
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(255, 51, 102, 0.5) !important;
        }
        
        /* Code block dengan background PUTIH */
        .stCodeBlock {
            background-color: #ffffff !important;
            border-radius: 15px !important;
            border: 3px solid #ffb3c6 !important;
        }
        
        code {
            color: #cc0044 !important;
            background-color: #fff5f8 !important;
            font-weight: 600 !important;
        }
        
        /* Scrollbar */
        ::-webkit-scrollbar {
            width: 10px;
            height: 10px;
        }
        
        ::-webkit-scrollbar-track {
            background: #ffe8f0;
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb {
            background: linear-gradient(135deg, #ff3366 0%, #ff5577 100%);
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: linear-gradient(135deg, #ff5577 0%, #ff6688 100%);
        }
        
        /* Placeholder text - ABU-ABU GELAP */
        ::placeholder {
            color: #999999 !important;
            opacity: 1 !important;
            font-weight: 400 !important;
        }
        
        input::placeholder,
        textarea::placeholder {
            color: #999999 !important;
            opacity: 1 !important;
        }
        
        /* Success/Info messages di main area */
        .stSuccess {
            background-color: #ffffff !important;
            border: 3px solid #52c41a !important;
            border-radius: 15px !important;
            color: #000000 !important;
        }
        
        .stWarning {
            background-color: #ffffff !important;
            border: 3px solid #faad14 !important;
            border-radius: 15px !important;
            color: #000000 !important;
        }
        
        .stError {
            background-color: #ffffff !important;
            border: 3px solid #ff4d4f !important;
            border-radius: 15px !important;
            color: #000000 !important;
        }
        
        /* Form submit button */
        .stForm button[kind="primaryFormSubmit"] {
            background: #ffffff !important;
            color: #cc0044 !important;
            border: 3px solid #ff3366 !important;
            font-weight: 700 !important;
        }
        
        .stForm button[kind="primaryFormSubmit"]:hover {
            background: linear-gradient(135deg, #ff3366 0%, #ff5577 100%) !important;
            color: #ffffff !important;
        }
        
        /* Remove default streamlit branding */
        .stApp header {
            background-color: transparent !important;
        }
        
        /* Markdown text color */
        .stMarkdown {
            color: #000000;
        }
        
        /* Main content paragraph */
        p {
            color: #333333;
        }
        </style>
    """, unsafe_allow_html=True)