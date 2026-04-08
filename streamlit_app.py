import streamlit as st
import hashlib

# 1. Funkce pro bezpečné hašování hesla
def make_hashes(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

def check_hashes(password, hashed_text):
    if make_hashes(password) == hashed_text:
        return True
    return False

# 2. Simulovaná databáze uživatelů (Jméno: Hašované heslo)
# Heslo pro 'dominik' je 'dom'
# Heslo pro 'user123' je 'heslo123'
users_db = {
    "dominik": make_hashes("dom"),
    "user123": make_hashes("heslo123"),
    "jana": make_hashes("květina")
}

# 3. Uživatelská data, která uvidí jen admin
private_data = [
    {"ID": 1, "Jméno": "dominik", "Role": "Admin", "Email": "dom@email.cz"},
    {"ID": 2, "Jméno": "user123", "Role": "Uživatel", "Email": "user@seznam.cz"},
    {"ID": 3, "Jméno": "jana", "Role": "Uživatel", "Email": "jana@gmail.com"},
]

def main():
    st.title("Zabezpečený Portál")

    menu = ["Domů", "Přihlášení"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Domů":
        st.subheader("Vítejte na hlavní stránce")
        st.write("Pro zobrazení dat se prosím přihlaste v menu vlevo.")

    elif choice == "Přihlášení":
        st.subheader("Sekce pro přihlášení")

        username = st.sidebar.text_input("Uživatelské jméno")
        password = st.sidebar.text_input("Heslo", type='password')

        if st.sidebar.button("Přihlásit se"):
            # Kontrola, zda uživatel existuje v naší "databázi"
            if username in users_db and check_hashes(password, users_db[username]):
                st.success(f"Vítejte zpět, {username}!")
                st.session_state['logged_in'] = True
                st.session_state['user'] = username
            else:
                st.error("Nesprávné jméno nebo heslo")

        # Logika pro zobrazení dat po přihlášení
        if st.session_state.get('logged_in'):
            if st.session_state['user'] == "dominik":
                st.warning("⚠️ Jste přihlášen jako ADMIN. Zde jsou uživatelská data:")
                # Zobrazení "ukradených" (uložených) dat v tabulce
                st.table(private_data)
            else:
                st.info("Jste přihlášen jako běžný uživatel. Nemáte oprávnění vidět databázi.")

if __name__ == '__main__':
    main()
