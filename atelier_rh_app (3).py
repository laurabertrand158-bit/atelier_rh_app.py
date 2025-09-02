import streamlit as st

st.set_page_config(page_title="Atelier RH interactif", layout="wide")

st.title("🧩 Atelier RH – Construisez votre package idéal")

# Choix du profil
profil = st.selectbox("Choisissez un profil type :", ["Jeune courtier", "Courtier senior", "Employé administratif"])

st.markdown("### 💰 Salaire")
salaire = st.slider("Niveau de salaire brut mensuel (€)", 2000, 7000, 3500, step=250)

st.markdown("### 🎁 Avantages extra-légaux")
avantages = st.multiselect("Sélectionnez les avantages :", [
    "Assurance groupe",
    "Assurance hospitalisation",
    "Ecochèques",
    "Chèques repas",
    "Bonus annuel",
    "Indemnité vélo",
    "Voiture de société",
    "Téléphone / abonnement",
    "13e mois"
])

st.markdown("### 🕒 Flexibilité")
flexibilite = st.multiselect("Choisissez les options de flexibilité :", [
    "Télétravail 2j/semaine",
    "Horaires flottants",
    "Semaine de 4 jours",
    "Congés supplémentaires",
    "Flexi-jobs"
])

st.markdown("### 🚲 Mobilité")
mobilite = st.multiselect("Choisissez les options de mobilité :", [
    "Budget mobilité",
    "Voiture électrique",
    "Vélo de société",
    "Abonnement transports publics",
    "Parking gratuit"
])

st.markdown("### 📚 Formation & développement")
formation = st.multiselect("Choisissez les options de développement :", [
    "Plan de formation annuel",
    "Accès à une plateforme e-learning",
    "Coaching individuel",
    "Participation à des conférences",
    "Federal Learning Account"
])

st.markdown("---")
st.subheader("📊 Synthèse du package RH")

st.write(f"**Profil sélectionné :** {profil}")
st.write(f"**Salaire brut mensuel :** {salaire} €")
st.write("**Avantages extra-légaux :**", ", ".join(avantages) if avantages else "Aucun")
st.write("**Flexibilité :**", ", ".join(flexibilite) if flexibilite else "Aucune")
st.write("**Mobilité :**", ", ".join(mobilite) if mobilite else "Aucune")
st.write("**Formation & développement :**", ", ".join(formation) if formation else "Aucune")

st.markdown("---")
st.info("👉 Vous pouvez imprimer cette page (Ctrl+P) pour exporter le package RH en PDF.")
