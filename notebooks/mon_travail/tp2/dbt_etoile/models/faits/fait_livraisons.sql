-- Fait des livraisons. Grain : un colis (colis_id), décrit par le flux JSON du transporteur.
-- À COMPLÉTER : joindre silver.suivi_colis à silver.orders. Colonnes attendues :
--   colis_id, order_id, date_expedition_id (date de remise au transporteur, AAAAMMJJ),
--   customer_id, transporteur, service, nb_evenements, nb_incidents, premier_incident,
--   duree_transit_h, en_retard
SELECT
    c.colis_id,

    c.order_id,

    CAST(
        date_format(o.order_delivered_carrier_date, 'yyyyMMdd')
        AS INT
    ) AS date_expedition_id,

    o.customer_id,

    c.transporteur,

    c.service,

    c.nb_evenements,

    c.nb_incidents,

    c.premier_incident,

    c.duree_transit_h,

    o.en_retard

FROM {{ source('silver', 'suivi_colis') }} AS c

JOIN {{ source('silver', 'orders') }} AS o
    ON c.order_id = o.order_id
