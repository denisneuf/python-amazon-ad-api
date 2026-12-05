Advertised product categories
=============================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-discovery-advertised-product-categories
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Discovery-AdvertisedProductCategories-V1_prod_3p.json

The advertised product categories of an advertiser.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    advertised_product_categories/list_advertised_product_categories

.. autoclass:: ad_api.api.dsp.DspDiscoveryAdvertisedProductCategories
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/advertisedProductCategories/list``
         - ``list_advertised_product_categories``
         - ``200``

    ### Notes

    Plain ``application/json``.

    **The only child of Discovery with no account id header**: just ``ClientId`` and ``Scope``.

    ### Example

    .. code-block:: python

        from ad_api.api import DspDiscoveryAdvertisedProductCategories

        client = DspDiscoveryAdvertisedProductCategories(account='my_account', debug=False)

        res = client.list_advertised_product_categories(...)
