import streamlit as st
from google import genai
import PIL.Image
import io

# Configuration de la page pour mobile
st.set_page_config(page_title="Gemini OCR Pro", page_icon="🔍", layout="centered")

st.title("🔍 Super OCR - Gemini 3")
st.write("Prenez une photo d'un document pour une extraction précise.")

# --- Configuration API ---
# Sur Streamlit Cloud, ajoutez votre clé dans 'Settings' > 'Secrets'
# GOOGLE_AI_STUDIO_API_KEY = "votre_cle"
api_key = st.secrets["GOOGLE_AI_STUDIO_API_KEY"]
client = genai.Client(api_key=api_key)

# --- Interface Mobile ---
option = st.radio("Source de l'image :", ["📸 Appareil Photo", "📁 Galerie / Fichier"])

if option == "📸 Appareil Photo":
    uploaded_file = st.camera_input("Scanner un document")
else:
    uploaded_file = st.file_uploader("Choisir une image...", type=["jpg", "jpeg", "png"])

# --- Prompt "Elite OCR" ---
# Ce prompt est conçu pour être ultra-performant et structuré
SYSTEM_PROMPT = """
Tu es un expert en reconnaissance optique de caractères (OCR) et en analyse de documents.
Analyse l'image fournie et extrais TOUT le texte avec une précision de 100%.

Instructions spécifiques :
1. STRUCTURE : Si l'image contient un tableau, reproduis-le en format Markdown.
2. JSON : Fournis une section finale en format JSON contenant les entités clés (ex: noms, dates, montants, numéros de facture, adresses).
3. FIDÉLITÉ : Ne corrige pas les fautes d'orthographe présentes sur le document original, mais signale-les si nécessaire.
4. LANGUE : Identifie et utilise la langue du document.
5. CHIFFRES : Sois extrêmement vigilant sur les chiffres (ne confonds pas '8' et 'B', ou '0' et 'D').

Réponds de manière structurée :
## 📝 Texte Transcrit
## 📊 Données Clés (JSON)
"""

if uploaded_file is not None:
    image = PIL.Image.open(uploaded_file)
    st.image(image, caption="Document chargé", use_container_width=True)
    
    if st.button("🚀 Lancer l'extraction", type="primary", use_container_width=True):
        with st.spinner("L'IA analyse le document..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3-flash-preview",
                    contents=[SYSTEM_PROMPT, image],
                    config={"response_mime_type": "text/plain"} 
                )
                
                st.success("Extraction terminée !")
                
                # Affichage des résultats
                st.markdown(response.text)
                
                # Bouton pour copier le texte (Streamlit gère bien ça)
                st.download_button("📥 Télécharger le résultat", response.text, file_name="extraction.txt")
                
            except Exception as e:
                st.error(f"Erreur : {e}")

st.divider()
st.caption("Propulsé par Gemini 3 Flash • Optimisé pour Mobile")
