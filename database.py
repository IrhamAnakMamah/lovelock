import sqlite3
import json
import base64
import streamlit as st
from datetime import datetime
from crypto.scrypt import scrypt_hash, verify_scrypt
from crypto.rc4 import rc4_encrypt_decrypt

def init_database():
    """Inisialisasi database SQLite"""
    conn = sqlite3.connect('lovelock_app.db', check_same_thread=False)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            encrypted_data TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            message_type TEXT NOT NULL,
            encrypted_content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (username) REFERENCES users(username)
        )
    ''')
    
    conn.commit()
    conn.close()
    
    if 'messages_cache' not in st.session_state:
        st.session_state.messages_cache = []

def get_db_connection():
    return sqlite3.connect('lovelock_app.db', check_same_thread=False)

def save_user(username, password):
    """Simpan user dengan password hash menggunakan Scrypt"""
    try:
        hashed, salt = scrypt_hash(password)
        user_data = json.dumps({
            'hash': base64.b64encode(hashed).decode(),
            'salt': base64.b64encode(salt).decode()
        })
        encrypted_data = rc4_encrypt_decrypt(user_data, "DB_SECRET_KEY")
        encrypted_b64 = base64.b64encode(encrypted_data).decode()
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO users (username, encrypted_data) VALUES (?, ?)',
            (username, encrypted_b64)
        )
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False
    except Exception as e:
        st.error(f"Error saving user: {str(e)}")
        return False

def verify_user(username, password):
    """Verifikasi user login"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT encrypted_data FROM users WHERE username = ?', (username,))
        result = cursor.fetchone()
        conn.close()
        
        if not result:
            return False
        
        encrypted_data = base64.b64decode(result[0])
        decrypted_data = rc4_encrypt_decrypt(encrypted_data, "DB_SECRET_KEY")
        user_data = json.loads(decrypted_data.decode())
        
        hashed = base64.b64decode(user_data['hash'])
        salt = base64.b64decode(user_data['salt'])
        
        return verify_scrypt(password, hashed, salt)
    except Exception as e:
        st.error(f"Error verifying user: {str(e)}")
        return False

def save_message(username, message_type, content):
    """Simpan pesan ke database"""
    try:
        message_data = json.dumps({
            'username': username,
            'type': message_type,
            'content': content,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
        encrypted_data = rc4_encrypt_decrypt(message_data, "MSG_SECRET_KEY")
        encrypted_b64 = base64.b64encode(encrypted_data).decode()
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO messages (username, message_type, encrypted_content) VALUES (?, ?, ?)',
            (username, message_type, encrypted_b64)
        )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        st.error(f"Error saving message: {str(e)}")
        return False

def get_messages(username):
    """Ambil pesan dari database"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT encrypted_content, created_at FROM messages WHERE username = ? ORDER BY created_at DESC',
            (username,)
        )
        results = cursor.fetchall()
        conn.close()
        
        messages = []
        for encrypted_msg, created_at in results:
            try:
                encrypted_data = base64.b64decode(encrypted_msg)
                decrypted_data = rc4_encrypt_decrypt(encrypted_data, "MSG_SECRET_KEY")
                message_data = json.loads(decrypted_data.decode())
                message_data['db_created_at'] = created_at
                messages.append(message_data)
            except:
                continue
        return messages
    except Exception as e:
        st.error(f"Error getting messages: {str(e)}")
        return []

def get_user_stats():
    """Ambil statistik database"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM users')
        total_users = cursor.fetchone()[0]
        cursor.execute('SELECT COUNT(*) FROM messages')
        total_messages = cursor.fetchone()[0]
        conn.close()
        return {'total_users': total_users, 'total_messages': total_messages}
    except:
        return {'total_users': 0, 'total_messages': 0}

def delete_message(username, message_index):
    """Hapus pesan dari database"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT id FROM messages WHERE username = ? ORDER BY created_at DESC LIMIT 1 OFFSET ?',
            (username, message_index)
        )
        result = cursor.fetchone()
        if result:
            cursor.execute('DELETE FROM messages WHERE id = ?', (result[0],))
            conn.commit()
            conn.close()
            return True
        conn.close()
        return False
    except Exception as e:
        st.error(f"Error deleting message: {str(e)}")
        return False