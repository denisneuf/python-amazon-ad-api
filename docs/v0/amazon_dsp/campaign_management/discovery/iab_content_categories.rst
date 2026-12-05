IAB content categories
======================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-discovery-iab-content
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Discovery-IABContentCategories-V1_prod_3p.json

The IAB content categories a campaign can target.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    iab_content_categories/list_iab_content_categories

.. autoclass:: ad_api.api.dsp.DspDiscoveryIabContentCategories
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/iabContentCategories/list``
         - ``list_iab_content_categories``
         - ``200``

    ### Notes

    One of the few here that speaks a ``vnd`` type: ``vnd.dspiabcontentcategories``.

    ``ClientId`` and ``Scope``; no account id.

    ### Example

    .. code-block:: python

        from ad_api.api import DspDiscoveryIabContentCategories

        client = DspDiscoveryIabContentCategories(account='my_account', debug=False)

        res = client.list_iab_content_categories(...)
