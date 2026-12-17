Deals management
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/deals-management
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GDspApiDeals_prod_3p.json

Creating and updating a deal. **Not the same contract as Deals performance and
exchanges**, which is a separate family with eight read routes.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    deals_management/create_deal
    deals_management/update_deal

.. autoclass:: ad_api.api.dsp.DspDealsManagement
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/inventory/deals``
         - ``create_deal``
         - ``201``
       * - ``PUT /dsp/inventory/deals/{dealId}``
         - ``update_deal``
         - ``200`` (no body)

    ### Notes

    Both speak ``vnd.dspDealResource``, version in whole.

    The create answers **201**; the update answers **200 with no body**.

    ``ClientId`` is required; ``Scope`` and ``AccountId`` are optional.

    ### Example

    .. code-block:: python

        from ad_api.api import DspDealsManagement

        client = DspDealsManagement(account='my_account', debug=False)

        client.create_deal(body={...})

        client.update_deal('<dealId>', body={...})
