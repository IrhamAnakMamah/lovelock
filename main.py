import streamlit as st
import time
import io
import hashlib
from PIL import Image

import styles
import database

from crypto.aes import aes_encrypt, aes_decrypt
from crypto.chacha20 import chacha20_encrypt_decrypt, chacha20_block
from crypto.steganography import lsb_encode, lsb_decode
from crypto import super_encrypt, super_decrypt

def main():
    st.set_page_config(
        page_title="💌 LoveLock - Surat Cinta Rahasia", 
        page_icon="💕", 
        layout="wide"
    )
    
    # Load custom CSS
    styles.load_custom_css()
    
    # Initialize database
    database.init_database()
    
    # Session state
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'username' not in st.session_state:
        st.session_state.username = None
    if 'show_animation' not in st.session_state:
        st.session_state.show_animation = False
    
    # Sidebar
    with st.sidebar:
        st.markdown('<div class="love-decoration">💕 💖 💗</div>', unsafe_allow_html=True)
        st.title("💌 LoveLock")
        st.markdown("*Surat Cinta Rahasia untuk Pasanganmu*")
        st.markdown("---")
        
        if st.session_state.logged_in:
            st.success(f"Hai Sayangku, **{st.session_state.username}** 💕")
            if st.button("👋 Logout", use_container_width=True):
                st.session_state.logged_in = False
                st.session_state.username = None
                st.rerun()
        else:
            st.info("💝 Masuk untuk mengirim surat cinta")
        
        st.markdown("---")
        st.markdown("### 🔐 Keamanan Enkripsi")
        st.markdown("""
        - 🔑 **Login**: Scrypt
        - 💾 **Database**: RC4 + SQLite
        - 💌 **Surat Cinta**: Vigenere + AES
        - 📁 **File**: ChaCha20
        - 🖼️ **Foto Rahasia**: LSB Steganografi
        """)
        
        st.markdown("---")
        st.markdown("### 📊 Statistik Cinta")
        stats = database.get_user_stats()
        st.metric("💑 Pasangan Terdaftar", stats['total_users'])
        st.metric("💕 Pesan Cinta", stats['total_messages'])
        
        st.markdown('<div class="love-decoration">💝 💞 💓</div>', unsafe_allow_html=True)
    
    # Main content
    if not st.session_state.logged_in:
        show_login_page()
    else:
        show_main_app()

def show_login_page():
    """Halaman Login/Register bertema romantis"""
    st.markdown('<div class="love-decoration">💕 💖 💗 💝 💞</div>', unsafe_allow_html=True)
    st.title("💌 Selamat Datang di LoveLock")
    st.markdown("### *Aplikasi Surat Cinta Terenkripsi untuk Pasangan* 💕")
    
    st.info("🔒 **LoveLock** melindungi pesan cinta kalian dengan enkripsi kelas militer. Kirim pesan rahasia yang hanya bisa dibaca oleh pasanganmu!")
    
    tab1, tab2 = st.tabs(["💝 Masuk", "💕 Daftar"])
    
    with tab1:
        st.subheader("💖 Login untuk Membuka Surat Cinta")
        with st.form("login_form"):
            username = st.text_input("👤 Username Kamu", placeholder="nama_kamu")
            password = st.text_input("🔐 Password Rahasia", type="password", placeholder="password rahasia")
            submit = st.form_submit_button("💕 Masuk ke LoveLock", use_container_width=True)
            
            if submit:
                if username and password:
                    with st.spinner("💫 Memverifikasi..."):
                        if database.verify_user(username, password):
                            st.session_state.logged_in = True
                            st.session_state.username = username
                            st.balloons()
                            st.success("💕 Selamat datang kembali, Sayang!")
                            time.sleep(1)
                            st.rerun()
                        else:
                            st.error("💔 Username atau password salah!")
                else:
                    st.warning("⚠️ Mohon isi semua kolom!")
    
    with tab2:
        st.subheader("💝 Daftar Sebagai Pasangan Baru")
        with st.form("register_form"):
            new_username = st.text_input("👤 Username Baru", placeholder="nama_kamu")
            new_password = st.text_input("🔐 Password Baru", type="password", placeholder="min. 6 karakter")
            confirm_password = st.text_input("✅ Konfirmasi Password", type="password", placeholder="ketik ulang password")
            submit = st.form_submit_button("💕 Daftar Sekarang", use_container_width=True)
            
            if submit:
                if new_username and new_password and confirm_password:
                    if new_password != confirm_password:
                        st.error("💔 Password tidak cocok!")
                    elif len(new_password) < 6:
                        st.error("💔 Password minimal 6 karakter!")
                    else:
                        with st.spinner("💫 Mendaftarkan..."):
                            if database.save_user(new_username, new_password):
                                st.balloons()
                                st.success("💕 Registrasi berhasil! Silakan login.")
                            else:
                                st.error("💔 Username sudah digunakan!")
                else:
                    st.warning("⚠️ Mohon isi semua kolom!")
    
    st.markdown('<div class="love-decoration">💓 💞 💝 💗 💖</div>', unsafe_allow_html=True)

def show_main_app():
    """Aplikasi utama bertema romantis"""
    st.markdown('<div class="love-decoration">💕 💖 💗 💝 💞 💓</div>', unsafe_allow_html=True)
    st.title("💌 LoveLock - Surat Cinta Rahasia")
    st.markdown(f"### Hai, **{st.session_state.username}**! Kirim pesan cinta ke pasanganmu 💕")
    
    # Show animation if triggered
    if st.session_state.show_animation:
        styles.show_love_animation()
        st.session_state.show_animation = False
    
    tabs = st.tabs([
        "💌 Surat Cinta Terenkripsi", 
        "📁 File Rahasia", 
        "🖼️ Foto Dengan Pesan Tersembunyi", 
        "📬 Kotak Surat Cinta"
    ])
    
    # Tab 1: Super Encryption
    with tabs[0]:
        st.header("💌 Surat Cinta Super Terenkripsi")
        st.markdown("*Tulis surat cinta yang dienkripsi 2x lipat: **Vigenere Cipher** (klasik) + **AES** (modern)*")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("✍️ Tulis Surat Cinta")
            st.markdown("💡 *Tips: Gunakan nama kalian sebagai kunci untuk lebih romantis!*")
            plaintext = st.text_area(
                "💕 Tulis pesan cinta di sini:", 
                height=200, 
                placeholder="Sayang, aku ingin bilang bahwa...",
                key="super_plain"
            )
            vigenere_key = st.text_input(
                "🔑 Kunci Pertama (Vigenere):", 
                type="password", 
                placeholder="Contoh: NAMAKAMU",
                key="vig_key_enc"
            )
            aes_key = st.text_input(
                "🔐 Kunci Kedua (AES):", 
                type="password", 
                placeholder="Password rahasia kalian",
                key="aes_key_enc"
            )
            
            if st.button("💕 Enkripsi Surat Cinta", use_container_width=True):
                if plaintext and vigenere_key and aes_key:
                    try:
                        ciphertext = super_encrypt(plaintext, vigenere_key, aes_key)
                        st.markdown('<div class="success-love">✨ Surat cinta berhasil dienkripsi! 💕</div>', unsafe_allow_html=True)
                        st.text_area("📨 Surat Terenkripsi (Kirim ini ke pasanganmu):", ciphertext, height=150)
                        database.save_message(st.session_state.username, "love_letter", ciphertext)
                        st.info(f"📊 Panjang surat: {len(plaintext)} karakter → Terenkripsi: {len(ciphertext)} karakter")
                    except Exception as e:
                        st.error(f"💔 Error: {str(e)}")
                else:
                    st.warning("⚠️ Mohon isi semua kolom!")
        
        with col2:
            st.subheader("💝 Buka Surat Cinta")
            st.markdown("💡 *Masukkan surat terenkripsi dari pasanganmu*")
            ciphertext_input = st.text_area(
                "📨 Paste surat terenkripsi:", 
                height=200,
                placeholder="Paste kode enkripsi di sini...",
                key="super_cipher"
            )
            vigenere_key_dec = st.text_input(
                "🔑 Kunci Pertama (Vigenere):", 
                type="password",
                placeholder="Kunci yang digunakan pasanganmu",
                key="vig_key_dec"
            )
            aes_key_dec = st.text_input(
                "🔐 Kunci Kedua (AES):", 
                type="password",
                placeholder="Password rahasia kalian",
                key="aes_key_dec"
            )
            
            if st.button("💖 Buka Surat Cinta", use_container_width=True):
                if ciphertext_input and vigenere_key_dec and aes_key_dec:
                    try:
                        decrypted_text = super_decrypt(ciphertext_input, vigenere_key_dec, aes_key_dec)
                        st.session_state.last_decrypted = decrypted_text
                        st.session_state.show_animation = True
                    except Exception as e:
                        st.error("💔 Kunci salah! Coba lagi dengan kunci yang benar.")
                        if 'last_decrypted' in st.session_state:
                            del st.session_state.last_decrypted
                else:
                    st.warning("⚠️ Mohon isi semua kolom!")
            
            # Show decrypted message
            if 'last_decrypted' in st.session_state and st.session_state.last_decrypted:
                styles.show_love_animation()
                st.markdown('<div class="success-love">💕 Pesan dari Pasanganmu 💕</div>', unsafe_allow_html=True)
                st.text_area("💌 Isi Surat:", st.session_state.last_decrypted, height=150)
                
                # Button to clear the message
                if st.button("✨ Tutup Pesan", key="clear_decrypt"):
                    del st.session_state.last_decrypted
                    st.session_state.show_animation = False
                    st.rerun()
    
    # Tab 2: File Encryption
    with tabs[1]:
        st.header("📁 Enkripsi File Rahasia untuk Pasangan")
        st.markdown("*Enkripsi foto, video, atau dokumen rahasia menggunakan **ChaCha20***")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🔒 Kunci File Rahasia")
            uploaded_file = st.file_uploader(
                "📤 Upload file untuk pasangan:", 
                type=["txt", "pdf", "docx", "jpg", "png", "mp4", "mp3"]
            )
            file_key = st.text_input(
                "🔐 Password File Rahasia:", 
                type="password",
                placeholder="Password yang hanya kalian berdua tahu",
                key="file_key_enc"
            )
            
            if st.button("🔒 Kunci File", use_container_width=True):
                if uploaded_file and file_key:
                    try:
                        file_data = uploaded_file.read()
                        encrypted_file = chacha20_encrypt_decrypt(file_data, file_key)
                        st.markdown('<div class="success-love">✨ File berhasil dikunci! 💕</div>', unsafe_allow_html=True)
                        st.download_button(
                            label="💾 Download File Terkunci",
                            data=encrypted_file,
                            file_name=f"locked_{uploaded_file.name}.enc",
                            mime="application/octet-stream",
                            use_container_width=True
                        )
                        database.save_message(st.session_state.username, "secret_file", f"File: {uploaded_file.name}")
                        st.info(f"📊 Ukuran: {len(file_data)} bytes → Terkunci: {len(encrypted_file)} bytes")
                    except Exception as e:
                        st.error(f"💔 Error: {str(e)}")
                else:
                    st.warning("⚠️ Upload file dan masukkan password!")
        
        with col2:
            st.subheader("🔓 Buka File Rahasia")
            encrypted_file_upload = st.file_uploader(
                "📥 Upload file terkunci dari pasangan:", 
                type=["enc"]
            )
            file_key_dec = st.text_input(
                "🔐 Password File:", 
                type="password",
                placeholder="Password rahasia kalian",
                key="file_key_dec"
            )
            original_filename = st.text_input(
                "📝 Nama file asli:", 
                placeholder="contoh: foto_kita.jpg"
            )
            
            if st.button("🔓 Buka File", use_container_width=True):
                if encrypted_file_upload and file_key_dec and original_filename:
                    try:
                        encrypted_data = encrypted_file_upload.read()
                        nonce = encrypted_data[:12]
                        encrypted_content = encrypted_data[12:]
                        
                        key_bytes = hashlib.sha256(file_key_dec.encode()).digest()
                        decrypted_data = b''
                        counter = 0
                        
                        for i in range(0, len(encrypted_content), 64):
                            key_stream = chacha20_block(key_bytes, counter, nonce)
                            block = encrypted_content[i:i+64]
                            decrypted_data += bytes([block[j] ^ key_stream[j] for j in range(len(block))])
                            counter += 1
                        
                        st.markdown('<div class="success-love">💕 File berhasil dibuka! 💕</div>', unsafe_allow_html=True)
                        st.download_button(
                            label="💾 Download File Asli",
                            data=decrypted_data,
                            file_name=original_filename,
                            mime="application/octet-stream",
                            use_container_width=True
                        )
                        st.balloons()
                    except:
                        st.error("💔 Password salah! Coba lagi.")
                else:
                    st.warning("⚠️ Lengkapi semua kolom!")
    
    # Tab 3: Steganography
    with tabs[2]:
        st.header("🖼️ Sembunyikan Pesan dalam Foto")
        st.markdown("*Teknik **LSB Steganografi**: Pesan rahasia tersembunyi di dalam foto yang terlihat normal!*")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("💕 Sembunyikan Pesan Cinta")
            st.markdown("💡 *Upload foto kenangan kalian, lalu sembunyikan pesan rahasia di dalamnya!*")
            stego_image = st.file_uploader(
                "📸 Upload foto kenangan:", 
                type=["png", "jpg", "jpeg"], 
                key="stego_enc"
            )
            secret_message = st.text_area(
                "💌 Pesan rahasia untuk pasangan:", 
                height=120,
                placeholder="Tulis pesan rahasia yang akan disembunyikan..."
            )
            stego_key = st.text_input(
                "🔐 Password Steganografi:", 
                type="password",
                placeholder="Password rahasia kalian",
                key="stego_key_enc"
            )
            
            if st.button("✨ Sembunyikan Pesan", use_container_width=True):
                if stego_image and secret_message and stego_key:
                    try:
                        image = Image.open(stego_image).convert("RGB")
                        encoded_image = lsb_encode(image, secret_message, stego_key)
                        
                        img_buffer = io.BytesIO()
                        encoded_image.save(img_buffer, format="PNG")
                        img_bytes = img_buffer.getvalue()
                        
                        st.markdown('<div class="success-love">✨ Pesan berhasil disembunyikan dalam foto! 💕</div>', unsafe_allow_html=True)
                        st.image(encoded_image, caption="🖼️ Foto dengan pesan tersembunyi (kirim ini ke pasanganmu)", use_container_width=True)
                        
                        st.download_button(
                            label="💾 Download Foto Rahasia",
                            data=img_bytes,
                            file_name="foto_rahasia.png",
                            mime="image/png",
                            use_container_width=True
                        )
                        database.save_message(st.session_state.username, "hidden_message", "Pesan tersembunyi dalam foto")
                        st.info(f"📊 Panjang pesan: {len(secret_message)} karakter | Kapasitas foto: {image.size[0] * image.size[1] * 3 // 8} bytes")
                    except Exception as e:
                        st.error(f"💔 Error: {str(e)}")
                else:
                    st.warning("⚠️ Lengkapi semua kolom!")
        
        with col2:
            st.subheader("💝 Baca Pesan Tersembunyi")
            st.markdown("💡 *Upload foto dari pasanganmu untuk membaca pesan rahasianya!*")
            stego_image_dec = st.file_uploader(
                "📸 Upload foto dari pasangan:", 
                type=["png"], 
                key="stego_dec"
            )
            stego_key_dec = st.text_input(
                "🔐 Password Steganografi:", 
                type="password",
                placeholder="Password rahasia kalian",
                key="stego_key_dec"
            )
            
            if st.button("💖 Baca Pesan Rahasia", use_container_width=True):
                if stego_image_dec and stego_key_dec:
                    try:
                        image = Image.open(stego_image_dec).convert("RGB")
                        decoded_message = lsb_decode(image, stego_key_dec)
                        
                        # Trigger animation
                        styles.show_love_animation()
                        
                        st.markdown('<div class="success-love">💕 Pesan Rahasia dari Pasanganmu 💕</div>', unsafe_allow_html=True)
                        st.text_area("💌 Pesan Tersembunyi:", decoded_message, height=120)
                        st.image(image, caption="🖼️ Foto dengan pesan tersembunyi", use_container_width=True)
                        st.balloons()
                    except:
                        st.error("💔 Password salah atau foto tidak mengandung pesan!")
                else:
                    st.warning("⚠️ Upload foto dan masukkan password!")
    
    # Tab 4: Saved Messages
    with tabs[3]:
        st.header("📬 Kotak Surat Cinta Tersimpan")
        st.markdown("*Semua surat cinta kalian tersimpan aman, terenkripsi dengan **RC4** dalam **SQLite Database***")
        
        messages = database.get_messages(st.session_state.username)
        
        if messages:
            st.markdown(f'<div class="success-love">💌 Kamu punya {len(messages)} surat cinta tersimpan</div>', unsafe_allow_html=True)
            
            for i, msg in enumerate(messages):
                # Icon berdasarkan tipe pesan
                icons = {
                    'love_letter': '💌',
                    'secret_file': '📁',
                    'hidden_message': '🖼️',
                    'super_text': '💕',
                    'file': '📦',
                    'steganography': '🎨'
                }
                icon = icons.get(msg['type'], '💝')
                
                with st.expander(f"{icon} Surat #{i+1} - {msg.get('db_created_at', 'N/A')}"):
                    col1, col2 = st.columns([4, 1])
                    
                    with col1:
                        msg_type_display = {
                            'love_letter': '💌 Surat Cinta Terenkripsi',
                            'secret_file': '📁 File Rahasia',
                            'hidden_message': '🖼️ Pesan Tersembunyi dalam Foto',
                            'super_text': '💕 Pesan Cinta',
                            'file': '📦 File Terenkripsi',
                            'steganography': '🎨 Steganografi'
                        }
                        st.write(f"**Tipe:** {msg_type_display.get(msg['type'], msg['type'])}")
                        st.write(f"**Waktu:** {msg.get('timestamp', 'N/A')}")
                        st.write(f"**Preview:**")
                        preview = msg['content'][:150] + "..." if len(msg['content']) > 150 else msg['content']
                        st.code(preview, language=None)
                    
                    with col2:
                        if st.button("🗑️", key=f"del_{i}", help="Hapus surat ini"):
                            if database.delete_message(st.session_state.username, i):
                                st.success("✅ Surat dihapus!")
                                time.sleep(0.5)
                                st.rerun()
                            else:
                                st.error("❌ Gagal menghapus!")
        else:
            st.info("📭 Kotak surat masih kosong. Mulai kirim surat cinta pertamamu!")
        
        st.markdown("---")
        st.markdown("### 📊 Statistik Surat Cinta Kamu")
        
        col1, col2, col3 = st.columns(3)
        
        text_count = sum(1 for m in messages if m['type'] in ['super_text', 'love_letter'])
        file_count = sum(1 for m in messages if m['type'] in ['file', 'secret_file'])
        stego_count = sum(1 for m in messages if m['type'] in ['steganography', 'hidden_message'])
        
        col1.metric("💌 Surat Cinta", text_count)
        col2.metric("📁 File Rahasia", file_count)
        col3.metric("🖼️ Foto Rahasia", stego_count)
        
        # Database Info
        st.markdown("---")
        st.markdown("### 💕 Informasi LoveLock")
        db_stats = database.get_user_stats()
        
        col1, col2 = st.columns(2)
        col1.metric("💑 Total Pasangan Terdaftar", db_stats['total_users'])
        col2.metric("💌 Total Surat Cinta di Database", db_stats['total_messages'])
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, #ff6b9d 0%, #ff8fab 100%); 
                    padding: 25px; 
                    border-radius: 20px; 
                    color: white; 
                    text-align: center;
                    margin-top: 20px;
                    box-shadow: 0 8px 25px rgba(255, 107, 157, 0.3);">
            <h4 style="color: white; margin-bottom: 15px;">🔒 Keamanan Terjamin</h4>
            <p style="color: white; line-height: 1.6;">
            Semua data di LoveLock terenkripsi menggunakan algoritma kriptografi standar industri.<br>
            Hanya kamu dan pasanganmu yang bisa membaca pesan-pesan rahasia ini! 💕
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Tips untuk pasangan
        st.markdown("---")
        st.markdown("### 💡 Tips Menggunakan LoveLock")
        
        tips_col1, tips_col2 = st.columns(2)
        
        with tips_col1:
            st.markdown("""
            **💌 Surat Cinta Terenkripsi:**
            - Gunakan nama kalian sebagai kunci Vigenere
            - Password AES: tanggal jadian atau kenangan spesial
            - Kirim kode terenkripsi via WhatsApp/Telegram
            
            **🖼️ Foto Rahasia:**
            - Upload foto kenangan kalian berdua
            - Sembunyikan pesan romantis di dalamnya
            - Foto terlihat normal, tapi ada pesan rahasia!
            """)
        
        with tips_col2:
            st.markdown("""
            **📁 File Rahasia:**
            - Enkripsi foto, video, atau dokumen spesial
            - Gunakan password yang hanya kalian berdua tahu
            - File aman dari mata orang lain
            
            **🔐 Keamanan:**
            - Jangan share password ke orang lain
            - Gunakan password yang kuat dan unik
            - Database terenkripsi otomatis dengan RC4
            """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 30px; margin-top: 20px;">
        <p style="font-size: 28px; color: #d43965; font-weight: 700; margin-bottom: 10px;">
            💕 Dibuat dengan Cinta untuk Pasangan di Seluruh Dunia 💕
        </p>
        <p style="font-size: 14px; color: #ff8fab; margin-top: 10px;">
            LoveLock v1.0 | Enkripsi: Scrypt, RC4, Vigenere, AES, ChaCha20, LSB Steganografi
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="love-decoration">💓 💞 💝 💗 💖 💕</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()