-- Dimension produit : une ligne par produit.
-- À COMPLÉTER, à partir de la source silver.products. Colonnes attendues :
--   product_id, categorie (catégorie en anglais), categorie_pt (catégorie en portugais),
--   poids_g, volume_cm3 (longueur x hauteur x largeur), nb_photos
SELECT
    product_id,

    product_category_en AS categorie,

    product_category_name AS categorie_pt,

    product_weight_g AS poids_g,

    product_length_cm
        * product_height_cm
        * product_width_cm AS volume_cm3,

    product_photos_qty AS nb_photos

FROM {{ source('silver', 'products') }}