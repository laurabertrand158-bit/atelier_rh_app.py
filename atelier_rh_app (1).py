
import streamlit as st

st.set_page_config(page_title="Atelier RH - Package 2025", layout="wide")

st.title("🧩 Atelier RH : Construire un package attractif et durable (2025)")

# Choix du profil
profil = st.selectbox("👤 Choisissez un profil type :", ["Jeune courtier", "Courtier senior", "Employé administratif"])

st.markdown("---")

# Catégorie : Salaire
st.header("💰 Salaire")
salaire = st.slider("Niveau de salaire brut annuel (€)", 25000, 90000, 45000, step=5000)

# Catégorie : Avantages extra-légaux
st.header("🎁 Avantages extra-légaux")
avantages = st.multiselect("Choisissez les avantages :", [
    "Chèques-repas",
    "Assurance groupe",
    "Assurance hospitalisation",
    "Ecochèques",
    "Bonus annuel",
    "13e mois"
])

# Catégorie : Flexibilité
st.header("🕒 Flexibilité")
flexibilite = st.multiselect("Choisissez les options de flexibilité :", [
    "Télétravail 2j/semaine",
    "Horaires flexibles",
    "Semaine de 4 jours",
    "Congés supplémentaires"
])

# Catégorie : Mobilité
st.header("🚲 Mobilité")
mobilite = st.multiselect("Choisissez les options de mobilité :", [
    "Vélo de société",
    "Voiture électrique",
    "Abonnement transports publics",
    "Budget mobilité"
])

# Catégorie : Formation
st.header("📚 Formation & développement")
formation = st.multiselect("Choisissez les options de développement :", [
    "Budget formation annuel",
    "Accès à une plateforme e-learning",
    "Coaching individuel",
    "Participation à des conférences"
])

st.markdown("---")

# Synthèse
st.subheader("📄 Synthèse du package RH sélectionné")

st.write(f"**Profil :** {profil}")
st.write(f"**Salaire brut annuel :** {salaire} €")
st.write("**Avantages extra-légaux :**", ", ".join(avantages) if avantages else "Aucun")
st.write("**Flexibilité :**", ", ".join(flexibilite) if flexibilite else "Aucune")
st.write("**Mobilité :**", ", ".join(mobilite) if mobilite else "Aucune")
st.write("**Formation :**", ", ".join(formation) if formation else "Aucune")

st.info("Vous pouvez imprimer cette page (Ctrl+P) pour exporter le package RH sélectionné.")
