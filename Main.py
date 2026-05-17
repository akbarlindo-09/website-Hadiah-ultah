import streamlit as st
import streamlit.components.v1 as components

# =========================================================================
# 1. KONFIGURASI HALAMAN
# =========================================================================
st.set_page_config(
    page_title="Birthday Surprise", 
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inisialisasi state koin/hati untuk game
if "collected" not in st.session_state:
    st.session_state.collected = 0
if "total" not in st.session_state:
    st.session_state.total = 14

# Inisialisasi Sakelar Halaman Utama
if "halaman_baru" not in st.session_state:
    st.session_state.halaman_baru = False


# =========================================================================
# 2. KONDISI A: MASUK KE GAME (SETELAH TOMBOL DIKLIK)
# =========================================================================
if st.session_state.halaman_baru:
    # CSS khusus untuk memaksa seluruh halaman luar Streamlit menjadi FULL BIRU MUDA
    st.markdown(
        """
        <style>
        /* Mengubah background aplikasi utama */
        .stApp {
            background-color: #E3F2FD !important; 
        }
        /* Mengubah container luar bawaan Streamlit agar ikut berwarna biru */
        div[data-testid="stAppViewContainer"] {
            background-color: #E3F2FD !important;
        }
        header, footer { visibility: hidden !important; }
        
        /* Memaksa konten game melebar 100% mengisi area kanan-kiri yang kosong */
        .block-container { 
            padding-top: 0rem !important; 
            padding-bottom: 0rem !important;
            padding-left: 0rem !important;   
            padding-right: 0rem !important;  
            max-width: 100% !important;      
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    
    # KODE GAME UTUH
    game_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body, html {{
                margin: 0; padding: 0; width: 100%; height: 100%;
                background-color: #E3F2FD;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                overflow: hidden;
                user-select: none;
            }}

            .main-container {{
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: flex-start;
                padding-top: 20px;
                text-align: center;
                position: relative;
                z-index: 100;
                pointer-events: none;
            }}

            .score-badge {{
                background-color: #FFF0F5;
                border: 2px solid #FFB6C1;
                border-radius: 50px;
                padding: 8px 25px;
                display: inline-flex;
                align-items: center;
                gap: 10px;
                font-weight: bold;
                color: #4A4A4A;
                font-size: 18px;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.02);
                pointer-events: auto;
            }}
            
            .airplane-icon {{
                transform: rotate(-45deg);
                display: inline-block;
            }}

            .instruction {{
                margin-top: 15px;
                font-size: 19px;
                font-weight: 800;
                color: #4A5568;
                letter-spacing: 1.5px;
            }}

            .falling-heart {{
                position: fixed;
                top: -150px;
                z-index: 10;
                animation: fall linear forwards;
                opacity: 0.75;
                filter: blur(2px);
                cursor: pointer;
                user-select: none;
                transition: transform 0.1s ease-out, opacity 0.1s ease-out;
            }}

            @keyframes fall {{
                0% {{
                    transform: translateY(0) rotate(0deg);
                    opacity: 0.75;
                }}
                90% {{ opacity: 0.75; }}
                100% {{
                    transform: translateY(125vh) rotate(360deg);
                    opacity: 0;
                }}
            }}

            /* CSS HALAMAN KEDUA (SURAT) */
            .letter-container {{
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                width: 100%;
                height: 100vh;
                background-color: #FFFFFF;
                position: absolute;
                top: 0;
                left: 0;
                z-index: 999;
                animation: fadeIn 0.5s ease-in-out;
                gap: 20px;
            }}

            .letter-title {{
                font-family: "Times New Roman", Times, serif;
                font-size: 26px;
                font-weight: bold;
                color: #333333;
                margin-bottom: 5px;
                opacity: 0;
                transform: translateY(10px);
                transition: all 0.5s ease-in-out;
                text-align: center;
            }}

            .letter-title.show {{
                opacity: 1;
                transform: translateY(0);
            }}

            .letter-image {{
                font-size: 300px;
                line-height: 1;
                cursor: pointer;
                transition: all 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
                display: flex;
                justify-content: center;
                align-items: center;
                text-align: center;
                box-sizing: border-box;
            }}

            /* KERTAS KUNING DENGAN TIMES NEW ROMAN */
            .letter-image.opened {{
                width: 320px;            
                height: 420px;            
                background-color: #D4AF37; 
                border-radius: 8px;       
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
                transform: scale(1.05);
                
                font-family: "Times New Roman", Times, serif; 
                font-size: 18px;          
                color: #000000;           
                padding: 25px;            
                line-height: 1.6;         
                display: block;           
                overflow-y: auto;         
                text-align: left; 
            }}

            .open-btn {{
                padding: 12px 35px;
                font-size: 18px;
                font-weight: bold;
                color: white;
                background-color: #FFB6C1;
                border: none;
                border-radius: 25px;
                cursor: pointer;
                box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
                user-select: none;
                pointer-events: auto;
                transition: all 0.3s ease;
            }}

            .open-btn:hover {{
                background-color: #FF9EAE;
                transform: scale(1.05);
            }}

            .open-btn.fade-out {{
                opacity: 0;
                transform: scale(0.8);
                pointer-events: none;
            }}

            @keyframes fadeIn {{
                from {{ opacity: 0; }}
                to {{ opacity: 1; }}
            }}
        </style>
    </head>
    <body>

        <div id="game-content" style="width:100%; height:100%;">
            <div class="main-container">
                <div class="score-badge">
                    <span class="airplane-icon">✈️</span>
                    <span id="display-score">Collected Hearts: {st.session_state.collected} / {st.session_state.total}</span>
                </div>
                <div class="instruction">TAP TO SHOOT THE HEART!</div>
            </div>
        </div>

        <script>
            let collected = {st.session_state.collected};
            const total = {st.session_state.total};
            let spawnInterval;

            function triggerWhiteScreen() {{
                clearInterval(spawnInterval);
                
                const activeHearts = document.querySelectorAll('.falling-heart');
                activeHearts.forEach(h => h.remove());
                
                const content = document.getElementById('game-content');
                if (content) {{
                    content.remove();
                }}
                
                document.body.style.backgroundColor = '#FFFFFF';
                document.documentElement.style.backgroundColor = '#FFFFFF';

                try {{
                    const parentContainer = window.parent.document.querySelector('div[data-testid="stAppViewContainer"]');
                    if (parentContainer) {{
                        parentContainer.style.setProperty('background-color', '#FFFFFF', 'important');
                    }}
                }} catch (e) {{
                    console.log("Akses bingkai luar dibatasi.");
                }}

                const letterDiv = document.createElement('div');
                letterDiv.classList.add('letter-container');
                
                letterDiv.innerHTML = '<div id="letter-title" class="letter-title"></div>' +
                                      '<div id="envelope" class="letter-image">✉️</div>' +
                                      '<button id="action-btn" class="open-btn" onclick="animateOpenLetter()">Buka Surat</button>';
                
                document.body.appendChild(letterDiv);
            }}

            function animateOpenLetter() {{
                const envelope = document.getElementById('envelope');
                const button = document.getElementById('action-btn');
                const title = document.getElementById('letter-title');
                
                if (envelope && button) {{
                    button.classList.add('fade-out');
                    
                    setTimeout(() => {{
                        if (title) {{
                            title.innerHTML = 'for Silvia Maharani';
                            title.classList.add('show');
                        }}

                        envelope.innerHTML = 'Haloooww sayangkuu cintakuu, disini aku mawu ngucapin selamat ulang tahun ke kamu. Aku tawu kamu mungkin bakal kaget kenapa aku ngebuatin ucapan ulang tahun buat kamu padahal aku bukan tipe orang yang ngerayain ultah, ini karena aku ngerasa prinsipku nggak bisa dipaksain ke kamu dan karena kamu sudah menghormati prinsipku dengan nggak merayakan ultahku jadi aku pengen menghormati prinsipmu dengan merayakan ulangtahunmu. maaf yaa kalau hadiahku terlalu simpel, tapi percayalah ini buatnya susah banget 😭, btw sweet seventeen yaa sayanggkuu semoga makin bahagia diumur yang menginjak dewasa ini dan sehat selaluuu cintakuuu ♥️ ';
                        
                        envelope.classList.add('opened'); 
                    }}, 150);
                }}
            }}

            function shootHeartAction(heartElement) {{
                if (collected < total) {{
                    collected++;
                }}
                
                document.getElementById('display-score').innerText = "Collected Hearts: " + collected + " / " + total;
                
                heartElement.style.transform = 'scale(0)';
                heartElement.style.opacity = '0';
                
                setTimeout(() => {{
                    if (heartElement.parentNode) {{
                        heartElement.remove();
                    }}
                }}, 100);

                if (collected >= total) {{
                    triggerWhiteScreen();
                }}
            }}

            function autoSpawnHeart() {{
                const heart = document.createElement('div');
                heart.classList.add('falling-heart');
                heart.innerHTML = '❤️';
                
                const xPos = Math.random() * (window.innerWidth - 120);
                heart.style.left = xPos + 'px';
                
                const size = Math.random() * 20 + 50; 
                heart.style.fontSize = size + 'px';
                
                const duration = Math.random() * 5 + 8; 
                heart.style.animationDuration = duration + 's';
                
                heart.addEventListener('click', function(e) {{
                    e.stopPropagation();
                    shootHeartAction(heart);
                }});
                
                document.body.appendChild(heart);
                
                setTimeout(() => {{ 
                    if(heart.parentNode) {{
                        heart.remove(); 
                    }}
                }}, duration * 1000);
            }}

            spawnInterval = setInterval(autoSpawnHeart, 700);
        </script>
    </body>
    </html>
    """
    
    # Jalankan komponen game mandiri ke web Streamlit
    components.html(game_html, height=1000, scrolling=False)


# =========================================================================
# 3. KONDISI B: HALAMAN UTAMA (TEMA ULANG TAHUN)
# =========================================================================
else:
    # CSS Magic Halaman Utama
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(135deg, #fce4ec 0%, #fce4ec 40%, #e1f5fe 100%);
        }

        header {visibility: hidden;}

        .main .block-container {
            display: flex;
            align-items: center;
            justify-content: center;
            height: 80vh;
            padding: 0;
        }

        .content-wrapper {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            width: 100%;
        }

        .title-text {
            font-family: 'Segoe UI', sans-serif;
            font-size: 30pt;
            font-weight: bold;
            color: #c2185b;
            margin-bottom: 5px;
            position: relative;
            display: inline-block;
            text-align: center;
        }

        .heart-on-top {
            position: absolute;
            font-size: 40pt; 
            top: -65px;
            left: 50%;
            transform: translateX(-50%); /* Disesuaikan menjadi -50% agar posisi hati benar-benar pas di tengah teks */
            color: #c2185b;
        }

        .sub-elements-wrapper {
            display: flex;
            flex-direction: column;
            align-items: center;
            margin-bottom: 15px;
        }

        .subtitle-text {
            font-family: 'Segoe UI', sans-serif;
            font-size: 14pt;
            color: #c2185b;
            margin-bottom: 15px;
            text-align: center;
            opacity: 0.8;
        }

        /* Perbaikan kecil pada margin tombol agar simetris di tengah */
        div.stButton {
            display: flex;
            justify-content: center;
            margin-left: 150px;
        }

        div.stButton > button {
            background-color: #c2185b;
            color: white;
            font-size: 14pt;
            padding: 10px 45px;
            border-radius: 50px;
            border: none;
            transition: 0.3s;
        }
        
        div.stButton > button:hover {
            transform: scale(1.05);
            background-color: #ad1457;
            color: white;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    # --- PERBAIKAN STRUKTUR LAYOUT (MENGGUNAKAN COLUMNS) ---
    # Membuat 3 kolom dengan rasio lebar [1, 2, 1] untuk memaksa konten mengunci di tengah layar lebar (Wide)
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown('<div class="content-wrapper">', unsafe_allow_html=True)

        st.markdown(
            """
            <div class="title-text">
                <span class="heart-on-top">❤️</span>
                selamat ulang tahun yaa sayangkuu
            </div>
            """, 
            unsafe_allow_html=True
        )

        st.markdown('<div class="sub-elements-wrapper">', unsafe_allow_html=True)
        st.markdown('<div class="subtitle-text">mulai gamenya yaa</div>', unsafe_allow_html=True)

        # Pemicu Perpindahan Halaman
        if st.button("Start with Love"):
            st.session_state.halaman_baru = True  
            st.rerun()                                

        st.markdown('</div>', unsafe_allow_html=True) 
        st.markdown('</div>', unsafe_allow_html=True)