Product Targeting
=================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-products/3-0/openapi/prod
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.sp.TargetsV3``

.. autoclass:: ad_api.api.sp.TargetsV3
   :noindex:
   :no-members:

.. _sp3-targets-targeting-clauses:

Targeting clauses
-----------------

.. _sp3-targets_create:

create_product_targets
~~~~~~~~~~~~~~~~~~~~~~

POST /sp/targets -- CreateSponsoredProductsTargetingClauses

.. automethod:: ad_api.api.sp.TargetsV3.create_product_targets
   :noindex:

.. _sp3-targets_update:

edit_product_targets
~~~~~~~~~~~~~~~~~~~~

PUT /sp/targets -- UpdateSponsoredProductsTargetingClauses

.. automethod:: ad_api.api.sp.TargetsV3.edit_product_targets
   :noindex:

.. _sp3-targets_delete:

delete_product_targets
~~~~~~~~~~~~~~~~~~~~~~

POST /sp/targets/delete -- DeleteSponsoredProductsTargetingClauses

.. automethod:: ad_api.api.sp.TargetsV3.delete_product_targets
   :noindex:

.. _sp3-targets_list:

list_product_targets
~~~~~~~~~~~~~~~~~~~~

POST /sp/targets/list -- ListSponsoredProductsTargetingClauses

.. automethod:: ad_api.api.sp.TargetsV3.list_product_targets
   :noindex:

.. _sp3-targets-product-targeting:

Product Targeting
-----------------

.. _sp3-targets_categories:

list_targets_categories
~~~~~~~~~~~~~~~~~~~~~~~

GET /sp/targets/categories -- getTargetableCategories

.. automethod:: ad_api.api.sp.TargetsV3.list_targets_categories
   :noindex:

.. _sp3-targets_categories_recs:

list_products_targets_categories_recommendations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sp/targets/categories/recommendations -- getCategoryRecommendationsForASINs

.. automethod:: ad_api.api.sp.TargetsV3.list_products_targets_categories_recommendations
   :noindex:

.. _sp3-targets_category_refinements:

list_products_targets_category_refinements
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sp/targets/category/{categoryId}/refinements -- getRefinementsForCategory

.. automethod:: ad_api.api.sp.TargetsV3.list_products_targets_category_refinements
   :noindex:

.. _sp3-targets_count:

get_products_targets_count
~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sp/targets/products/count -- getTargetableASINCounts

.. automethod:: ad_api.api.sp.TargetsV3.get_products_targets_count
   :noindex: