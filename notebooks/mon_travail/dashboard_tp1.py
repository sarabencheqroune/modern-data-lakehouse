"""TP 1 — Tableau de bord des ventes Olist.

Lancement, depuis un terminal JupyterLab (menu File > New > Terminal) :
    streamlit run notebooks/mon_travail/dashboard_tp1.py --server.address 0.0.0.0 --server.port 8501
puis ouvrir http://localhost:8501 . Le tableau de bord se recharge à chaque enregistrement du fichier.

Documentation utile :
    Streamlit : https://docs.streamlit.io/develop/api-reference
    Plotly Express : https://plotly.com/python/plotly-express/
"""
import plotly.express as px
import streamlit as st
from pyspark.sql import SparkSession

st.set_page_config(
    page_title="Olist — Ventes",
    page_icon="📦",
    layout="wide"
)


@st.cache_resource
def session_spark():
    return (
        SparkSession.builder
        .appName("dashboard-tp1")
        .config("spark.driver.memory", "1g")
        .getOrCreate()
    )


@st.cache_data(ttl=300)
def lire(table):
    return session_spark().table(
        f"lakehouse.gold.{table}"
    ).toPandas()


# Chargement des données Gold
mensuel = lire("ventes_mensuelles").sort_values("mois")
categories = lire("ventes_categorie")
livraison = lire("livraison_etat")
predictions = lire("predictions_retard")


# Filtre de période
st.sidebar.header("Filtres")

mois = mensuel["mois"].tolist()

debut, fin = st.sidebar.select_slider(
    "Période",
    options=mois,
    value=(mois[0], mois[-1])
)

periode = mensuel[
    (mensuel["mois"] >= debut)
    & (mensuel["mois"] <= fin)
]

st.title("📦 Olist — Suivi des ventes")

st.caption(
    f"Période : {debut} → {fin} | Source : couche Gold"
)


# 1. Indicateurs clés
ca = periode["chiffre_affaires"].sum()
nb_commandes = periode["nb_commandes"].sum()

panier_moyen = (
    ca / nb_commandes if nb_commandes else 0
)

nb_livrees = livraison["nb_livrees"].sum()

taux_retard = (
    (livraison["taux_retard"] * livraison["nb_livrees"]).sum()
    / nb_livrees
    if nb_livrees else 0
)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Chiffre d'affaires", f"{ca:,.2f} R$")
c2.metric("Commandes", f"{nb_commandes:,}")
c3.metric("Panier moyen", f"{panier_moyen:,.2f} R$")
c4.metric("Taux de retard global", f"{taux_retard:.1f} %")


# 2. Chiffre d'affaires mensuel
st.subheader("Évolution mensuelle des ventes")

fig1 = px.line(
    periode,
    x="mois",
    y="chiffre_affaires",
    markers=True,
    labels={
        "mois": "Mois",
        "chiffre_affaires": "Chiffre d'affaires (R$)"
    }
)

st.plotly_chart(fig1, use_container_width=True)


# 3. Top 10 des catégories
st.subheader("Top 10 des catégories de produits")

top10 = categories.nlargest(
    10,
    "chiffre_affaires"
).sort_values("chiffre_affaires")

fig2 = px.bar(
    top10,
    x="chiffre_affaires",
    y="product_category_en",
    orientation="h",
    color="chiffre_affaires",
    labels={
        "product_category_en": "Catégorie",
        "chiffre_affaires": "Chiffre d'affaires (R$)"
    }
)

st.plotly_chart(fig2, use_container_width=True)


# 4. Livraison par état
st.subheader("Taux de retard par état")

livraison_triee = livraison.sort_values(
    "taux_retard",
    ascending=False
)

fig3 = px.bar(
    livraison_triee,
    x="customer_state",
    y="taux_retard",
    color="taux_retard",
    color_continuous_scale="RdYlGn_r",
    labels={
        "customer_state": "État",
        "taux_retard": "Taux de retard (%)"
    }
)

st.plotly_chart(fig3, use_container_width=True)


# 5. Commandes à risque
st.subheader("Prédiction des commandes à risque")

seuil = st.slider(
    "Seuil de risque de retard",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.05
)

risques = predictions[
    predictions["proba_retard"] >= seuil
].sort_values(
    "proba_retard",
    ascending=False
)

nb_risques = len(risques)

part_retard = (
    100 * risques["en_retard"].mean()
    if nb_risques else 0
)

col1, col2 = st.columns(2)

col1.metric(
    "Commandes signalées",
    f"{nb_risques:,}"
)

col2.metric(
    "Retards réellement observés",
    f"{part_retard:.1f} %"
)

st.dataframe(
    risques,
    use_container_width=True
)

st.caption(
    "Le filtre de période s'applique aux ventes mensuelles. "
    "Les catégories, les livraisons et les prédictions "
    "utilisent leurs agrégats et périodes disponibles."
)

st.caption("Data Lakehouse — Sara Bencheqroune & Hiba Oujaanine")
