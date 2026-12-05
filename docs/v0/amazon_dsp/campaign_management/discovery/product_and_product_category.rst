Product and Product Category
============================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-category-discovery
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Discovery-ProductandProductCategory_prod_3p.json

The products and product categories a campaign can target.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    product_and_product_category/list_product_categories
    product_and_product_category/list_products
    product_and_product_category/list_product_categories_v2
    product_and_product_category/list_products_v2

.. autoclass:: ad_api.api.dsp.DspDiscoveryProducts
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/productCategories/list``
         - ``list_product_categories``
         - ``200``
       * - ``POST /dsp/v1/products/list``
         - ``list_products``
         - ``200``
       * - ``POST /dsp/v2/productCategories/list``
         - ``list_product_categories_v2``
         - ``200``
       * - ``POST /dsp/v2/products/list``
         - ``list_products_v2``
         - ``200``

    ### Notes

    ``v1`` speaks ``vnd.dspproductcategories`` and ``vnd.dspproducts``; **``v2`` speaks plain ``application/json``**.

    The generation is in the **path**, not in the media type: two methods, not a ``version`` argument.

    ``ClientId`` and ``AccountId`` required, ``Scope`` optional.

    ### Example

    .. code-block:: python

        from ad_api.api import DspDiscoveryProducts

        client = DspDiscoveryProducts(account='my_account', debug=False)

        res = client.list_product_categories(...)
