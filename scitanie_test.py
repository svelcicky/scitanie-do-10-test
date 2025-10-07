import streamlit as st
import random

st.set_page_config(page_title="🧮 Test sčítania do 10", page_icon="🧠", layout="centered")

# Inicializácia stavu
if "pocet" not in st.session_state:
    st.session_state.pocet = 0
if "spravne" not in st.session_state:
    st.session_state.spravne = 0
if "chybne_priklady" not in st.session_state:
    st.session_state.chybne_priklady = []
if "a" not in st.session_state:
    st.session_state.a = random.randint(0, 10)
if "b" not in st.session_state:
    st.session_state.b = random.randint(0, 10)
if "ukoncene" not in st.session_state:
    st.session_state.ukoncene = False
if "input_key" not in st.session_state:
    st.session_state.input_key = 0  # kľúč na znovunačítanie textového poľa

st.title("🧠 Test sčítania do 10")

def novy_priklad():
    st.session_state.a = random.randint(0, 10)
    st.session_state.b = random.randint(0, 10)
    while st.session_state.a + st.session_state.b > 10:
        st.session_state.a = random.randint(0, 10)
        st.session_state.b = random.randint(0, 10)
    st.session_state.input_key += 1  # zmeníme key, aby sa vstupné pole obnovilo

def novy_test():
    st.session_state.pocet = 0
    st.session_state.spravne = 0
    st.session_state.chybne_priklady = []
    st.session_state.ukoncene = False
    st.session_state.input_key = 0
    novy_priklad()

if not st.session_state.ukoncene:
    st.write(f"Príklad č. {st.session_state.pocet + 1} z 10")
    st.subheader(f"{st.session_state.a} + {st.session_state.b} = ?")

    odpoved = st.text_input("Tvoja odpoveď:", key=f"odpoved_{st.session_state.input_key}")

    if odpoved:
        if odpoved.isdigit():
            vysledok = int(odpoved)
            spravny = st.session_state.a + st.session_state.b
            if vysledok == spravny:
                st.session_state.spravne += 1
                st.session_state.pocet += 1
                st.success("✅ Správne!")
                if st.session_state.pocet >= 10:
                    st.session_state.ukoncene = True
                else:
                    novy_priklad()
                st.rerun()
            else:
                st.error("❌ Nesprávne, skús znova.")
                zaznam = f"{st.session_state.a} + {st.session_state.b} = {vysledok} (správne: {spravny})"
                if zaznam not in st.session_state.chybne_priklady:
                    st.session_state.chybne_priklady.append(zaznam)
        else:
            st.warning("Prosím, zadaj len číslo.")
else:
    st.success("🎉 Test dokončený!")
    percenta = round(st.session_state.spravne / 10 * 100, 1)
    st.write(f"**Správne odpovede:** {st.session_state.spravne} / 10 ({percenta}%)")

    if st.session_state.chybne_priklady:
        st.subheader("❌ Nesprávne príklady, ktoré si mal:")
        for p in st.session_state.chybne_priklady:
            st.write("-", p)
    else:
        st.success("Perfektné! Všetko bolo správne 🎯")

    if st.button("🔁 Nový test"):
        novy_test()
        st.rerun()
