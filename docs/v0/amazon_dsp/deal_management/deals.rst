Deals performance and exchanges
===============================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/deals-performance-and-exchanges
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Deals_prod_3p.json

The deals of the account, their performance, their exchanges and their attributes.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    deals/list_deals
    deals/list_deal_performance
    deals/list_deal_exchanges
    deals/list_inferred_attributes
    deals/get_deal_inferred_attributes
    deals/list_deal_supply_sellers
    deals/list_deal_line_items
    deals/list_inventory_source_deals

.. autoclass:: ad_api.api.dsp.DspDeals
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/inventory/deals/list``
         - ``list_deals``
         - ``200``
       * - ``POST /dsp/inventory/deals/performance/list``
         - ``list_deal_performance``
         - ``200``
       * - ``POST /dsp/inventory/deals/exchanges/list``
         - ``list_deal_exchanges``
         - ``200``
       * - ``POST /dsp/inventory/deals/inferredAttributes/list``
         - ``list_inferred_attributes``
         - ``200``
       * - ``GET /dsp/inventory/deals/{dealId}/inferredAttributes``
         - ``get_deal_inferred_attributes``
         - ``200``
       * - ``POST /dsp/inventory/deals/{dealId}/inferredAttributes/supplySellers/list``
         - ``list_deal_supply_sellers``
         - ``200``
       * - ``GET /dsp/inventory/deals/{dealId}/lineItems``
         - ``list_deal_line_items``
         - ``200``
       * - ``POST /dsp/inventorySourceDeals/list``
         - ``list_inventory_source_deals``
         - ``200``

    ### Notes

    Everything is ``vnd.deals`` except the last route, which speaks ``vnd.dspinventorysourcedeals``.

    **All nine answer 200: nothing here writes.**

    ``/dsp/inventorySourceDeals/list`` has no ``inventory/`` in the middle.

    ### Example

    .. code-block:: python

        from ad_api.api import DspDeals

        client = DspDeals(account='my_account', debug=False)

        res = client.list_deals(...)
