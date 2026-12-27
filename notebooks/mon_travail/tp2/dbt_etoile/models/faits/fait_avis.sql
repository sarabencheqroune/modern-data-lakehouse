-- Fait des avis. Grain : l'avis d'une commande (review_id, order_id).
-- À COMPLÉTER : joindre silver.avis à silver.orders. Colonnes attendues :
--   review_id, order_id, date_avis_id (date de création de l'avis, entier AAAAMMJJ),
--   customer_id, note, est_negatif, a_commentaire (au moins un mot), nb_mots,
--   en_retard, delai_livraison_jours
-- Modèle à suivre : models/faits/fait_ventes.sql
SELECT
    a.review_id,

    a.order_id,

    CAST(
        date_format(a.review_creation_date, 'yyyyMMdd')
        AS INT
    ) AS date_avis_id,

    o.customer_id,

    a.review_score AS note,

    a.est_negatif,

    (a.nb_mots > 0) AS a_commentaire,

    a.nb_mots,

    o.en_retard,

    o.delai_livraison_jours

FROM {{ source('silver', 'avis') }} AS a

JOIN {{ source('silver', 'orders') }} AS o
    ON a.order_id = o.order_id
