Inventory source exchanges
==========================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-discovery-inventory-source-exchanges
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Discovery-InventorySourceExchanges-V1_prod_3p.json

The exchanges inventory can come from.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    inventory_source_exchanges/list_inventory_source_exchanges

.. autoclass:: ad_api.api.dsp.DspDiscoveryInventorySourceExchanges
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/inventorySourceExchanges/list``
         - ``list_inventory_source_exchanges``
         - ``200``

    ### Notes

    Plain ``application/json``.

    ``ClientId`` required; ``Scope`` and ``AccountId`` optional.

    ### Example

    .. code-block:: python

        from ad_api.api import DspDiscoveryInventorySourceExchanges

        client = DspDiscoveryInventorySourceExchanges(account='my_account', debug=False)

        res = client.list_inventory_source_exchanges(...)
