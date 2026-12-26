import hashlib, hmac, os, re, sqlite3
from database import query

def hash_password(pw, salt=None):
    salt = salt or os.urandom(16)
    return salt.hex() + ":" + hashlib.scrypt(pw.encode(), salt=salt, n=2**14, r=8, p=1).hex()

def verify(pw, stored):
    salt = bytes.fromhex(stored.split(":")[0])
    return hmac.compare_digest(hash_password(pw, salt), stored)

def register(name, email, pw, phone):
    email = email.strip().lower()
    if not name.strip() or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) or len(pw) < 8:
        return "Enter a name, a valid email and a password of 8+ characters."
    try:
        query("INSERT INTO customers(name,email,password_hash,phone) VALUES(?,?,?,?)",
              (name.strip(), email, hash_password(pw), phone))
    except sqlite3.IntegrityError:
        return "That email is already registered."

def login(table, field, value, pw):
    # table and field are fixed strings from our own code
    rows = query(f"SELECT * FROM {table} WHERE {field}=?", (value.strip().lower(),))
    return rows[0] if rows and verify(pw, rows[0]["password_hash"]) else None

def seed_admin():
    user, pw = os.getenv("ADMIN_USERNAME"), os.getenv("ADMIN_PASSWORD")
    if user and pw:
        query("INSERT OR IGNORE INTO admins(username,password_hash) VALUES(?,?)",
              (user.lower(), hash_password(pw)))