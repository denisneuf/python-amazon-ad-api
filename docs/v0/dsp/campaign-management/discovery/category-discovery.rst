Product and Product Category
============================

.. list-table::
   :header-rows: 0
   :widths: 30 70

   * - Vendor docs
     - `https://advertising.amazon.com/API/docs/en-us/dsp-category-discovery <https://advertising.amazon.com/API/docs/en-us/dsp-category-discovery>`_
   * - Specification
     - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Discovery-ProductandProductCategory_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Discovery-ProductandProductCategory_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.dsp.discovery_products.DspDiscoveryProducts``

.. autoclass:: ad_api.api.dsp.discovery_products.DspDiscoveryProducts
   :noindex:
   :no-members:

.. _dsp-product-discovery-tag:

Product Discovery
-----------------

.. _dsp-discovery-product-list:

list_products
~~~~~~~~~~~~~

POST /dsp/v1/products/list -- dspContextualTargetingProductOptionsV1

.. automethod:: ad_api.api.dsp.discovery_products.DspDiscoveryProducts.list_products
   :noindex:

.. _dsp-discovery-product-list-v2:

list_products_v2
~~~~~~~~~~~~~~~~

POST /dsp/v2/products/list -- dspContextualTargetingProductOptionsV2

.. automethod:: ad_api.api.dsp.discovery_products.DspDiscoveryProducts.list_products_v2
   :noindex:

.. _dsp-productcategory-discovery-tag:

ProductCategory Discovery
-------------------------

.. _dsp-discovery-product-cats-list:

list_product_categories
~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/productCategories/list -- dspContextualTargetingProductCategoryOptionsV1

.. automethod:: ad_api.api.dsp.discovery_products.DspDiscoveryProducts.list_product_categories
   :noindex:

.. _dsp-discovery-product-cats-list-v2:

list_product_categories_v2
~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/v2/productCategories/list -- dspContextualTargetingProductCategoryOptionsV2

.. automethod:: ad_api.api.dsp.discovery_products.DspDiscoveryProducts.list_product_categories_v2
   :noindex: