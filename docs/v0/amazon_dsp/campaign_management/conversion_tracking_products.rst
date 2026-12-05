Conversion Tracking - Products
==============================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-ad-group-cvrtracking-products
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/CampaignConversionTracking-Products-V1_prod_3p.json

Which products a campaign conversion tracks.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    conversion_tracking_products/list_conversion_tracking_products
    conversion_tracking_products/create_conversion_tracking_products
    conversion_tracking_products/delete_conversion_tracking_products

.. autoclass:: ad_api.api.dsp.DspConversionTrackingProducts
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``GET /dsp/v1/campaigns/{campaignId}/conversionTracking/products``
         - ``list_conversion_tracking_products``
         - ``200``
       * - ``POST /dsp/v1/campaigns/{campaignId}/conversionTracking/products``
         - ``create_conversion_tracking_products``
         - ``207``
       * - ``POST /dsp/v1/campaigns/{campaignId}/conversionTracking/products/delete``
         - ``delete_conversion_tracking_products``
         - ``207``

    ### Notes

    Plain ``application/json``, no version.

    ``ClientId`` and ``AccountId`` required, ``Scope`` optional.

    The read answers 200; both writes **207**.

    ### Example

    .. code-block:: python

        from ad_api.api import DspConversionTrackingProducts

        client = DspConversionTrackingProducts(account='my_account', debug=False)

        res = client.list_conversion_tracking_products(...)
