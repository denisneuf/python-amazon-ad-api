Product targeting categories
============================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/openapi/prod#tag/TargetingCategories
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-brands/4-0/openapi.json
    * - **Class**
      - ``ad_api.api.sb.targeting_categories.TargetingCategories``

.. autoclass:: ad_api.api.sb.targeting_categories.TargetingCategories
   :noindex:
   :no-members:

Negative brand recommendations are documented on the Recommendations page.

.. _v4-list-categories:

list_categories
---------------

GET /sb/targets/categories -- SBTargetingGetTargetableCategories

Returns a list of product targeting categories.

.. automethod:: ad_api.api.sb.targeting_categories.TargetingCategories.list_categories
   :noindex:

.. _v4-get-product-count:

get_product_count
-----------------

POST /sb/targets/products/count -- SBTargetingGetTargetableASINCounts

Returns the product count for a category.

.. automethod:: ad_api.api.sb.targeting_categories.TargetingCategories.get_product_count
   :noindex:

.. _v4-list-refinements:

list_refinements
----------------

GET /sb/targets/categories/{categoryRefinementId}/refinements -- SBTargetingGetRefinementsForCategory

Returns a list of refinements for a category.

.. automethod:: ad_api.api.sb.targeting_categories.TargetingCategories.list_refinements
   :noindex:
