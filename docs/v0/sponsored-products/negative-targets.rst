Negative Targets
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-products/3-0/openapi/prod
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredProducts_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.sp.NegativeTargetsV3``

.. autoclass:: ad_api.api.sp.NegativeTargetsV3
   :noindex:
   :no-members:

.. _sp3-negtargets-negative-targeting-clauses:

Negative targeting clauses
--------------------------

.. _sp3-negtargets_create:

create_negative_product_targets
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sp/negativeTargets -- CreateSponsoredProductsNegativeTargetingClauses

.. automethod:: ad_api.api.sp.NegativeTargetsV3.create_negative_product_targets
   :noindex:

.. _sp3-negtargets_update:

edit_negative_product_targets
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

PUT /sp/negativeTargets -- UpdateSponsoredProductsNegativeTargetingClauses

.. automethod:: ad_api.api.sp.NegativeTargetsV3.edit_negative_product_targets
   :noindex:

.. _sp3-negtargets_delete:

delete_negative_product_targets
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sp/negativeTargets/delete -- DeleteSponsoredProductsNegativeTargetingClauses

.. automethod:: ad_api.api.sp.NegativeTargetsV3.delete_negative_product_targets
   :noindex:

.. _sp3-negtargets_list:

list_negative_product_targets
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sp/negativeTargets/list -- ListSponsoredProductsNegativeTargetingClauses

.. automethod:: ad_api.api.sp.NegativeTargetsV3.list_negative_product_targets
   :noindex:

.. _sp3-negtargets-product-targeting:

Product Targeting
-----------------

.. _sp3-negtargets_brands_recommendations:

list_negative_targets_brands_recommendations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /sp/negativeTargets/brands/recommendations -- getNegativeBrands

.. automethod:: ad_api.api.sp.NegativeTargetsV3.list_negative_targets_brands_recommendations
   :noindex:

.. _sp3-negtargets_brands_search:

list_negative_targets_brands_search
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /sp/negativeTargets/brands/search -- searchBrands

.. automethod:: ad_api.api.sp.NegativeTargetsV3.list_negative_targets_brands_search
   :noindex: