import streamlit as st
import base64

# Caesar Cipher (shift tetap)
def caesar_encrypt(text, shift=5):
    result = ""
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def caesar_decrypt(text, shift=5):
    return caesar_encrypt(text, -shift)


# XOR Cipher (key tetap)
def xor_encrypt(text, key="securekey"):
    return "".join(chr(ord(text[i]) ^ ord(key[i % len(key)])) for i in range(len(text)))


# Streamlit UI
st.title("🔐 Simple Hybrid Cipher - Caesar + XOR (Base64 Output)")
st.write("Program enkripsi & dekripsi otomatis tanpa input kunci")

mode = st.radio("Pilih mode:", ["Enkripsi", "Dekripsi"])
text = st.text_area("Masukkan teks:")

if st.button("Jalankan"):
    if not text:
        st.warning("Masukkan teks dulu ya!")
    else:
        if mode == "Enkripsi":
            step1 = caesar_encrypt(text)
            step2 = xor_encrypt(step1)
            encoded = base64.b64encode(step2.encode()).decode()
            st.success("✅ Hasil Enkripsi (Base64):")
            st.code(encoded)
        else:
            try:
                decoded = base64.b64decode(text.encode()).decode()
                step1 = xor_encrypt(decoded)
                step2 = caesar_decrypt(step1)
                st.success("🔓 Hasil Dekripsi:")
                st.code(step2)
            except:
                st.error("Teks yang dimasukkan bukan format enkripsi yang valid!")
                
