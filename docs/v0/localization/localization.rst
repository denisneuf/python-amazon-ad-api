Localization
============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/localization
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Localization_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Localization_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.localization.Localization``

Localization operations.

.. autoclass:: ad_api.api.localization.Localization
   :noindex:
   :no-members:

.. _localization-currency-localization:

Currency Localization
---------------------

.. _localization-get-currency:

get_currency
~~~~~~~~~~~~

POST /currencies/localize -- getLocalizedCurrencies

Gets an array of localized currencies in their target marketplaces.

.. automethod:: ad_api.api.localization.Localization.get_currency
   :noindex:

.. _localization-get-currency-extended:

get_currency_extended
~~~~~~~~~~~~~~~~~~~~~

Helper over the same endpoint as ``get_currency``; it is not a separate
vendor operation.

.. automethod:: ad_api.api.localization.Localization.get_currency_extended
   :noindex:

.. _localization-keyword-localization:

Keyword Localization
--------------------

.. _localization-get-keywords:

get_keywords
~~~~~~~~~~~~

POST /keywords/localize -- getLocalizedKeywords

Returns localized keywords.

.. automethod:: ad_api.api.localization.Localization.get_keywords
   :noindex:

.. _localization-product-localization:

Product Localization
--------------------

.. _localization-get-products:

get_products
~~~~~~~~~~~~

POST /products/localize -- getLocalizedProducts

Returns localized products.

.. automethod:: ad_api.api.localization.Localization.get_products
   :noindex:

.. _localization-targeting-expression-localization:

Targeting Expression Localization
---------------------------------

.. _localization-get-targeting-expression:

get_targeting_expression
~~~~~~~~~~~~~~~~~~~~~~~~

POST /targetingExpression/localize -- getLocalizedTargetingExpression

Localizes targeting expressions used for advertising targeting.

.. automethod:: ad_api.api.localization.Localization.get_targeting_expression
   :noindex:
