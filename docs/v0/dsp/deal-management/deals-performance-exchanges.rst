Deals Performance and Exchanges
===============================

.. list-table::
   :header-rows: 0
   :widths: 30 70

   * - Vendor docs
     - `https://advertising.amazon.com/API/docs/en-us/dsp-deals-3p <https://advertising.amazon.com/API/docs/en-us/dsp-deals-3p>`_
   * - Specification
     - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Deals_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Deals_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.dsp.deals.DspDeals``

.. autoclass:: ad_api.api.dsp.deals.DspDeals
   :noindex:
   :no-members:

.. _dsp-deals-deal-tag:

Deal
----

Endpoints para listar deals y sus line items asociados.

.. _dsp-deals-list-deals:

list_deals
~~~~~~~~~~

POST /dsp/inventory/deals/list -- listDealsDspDeals

Retrieves a list of deals matching the specified filters.

.. automethod:: ad_api.api.dsp.deals.DspDeals.list_deals
   :noindex:

.. _dsp-deals-list-deal-line-items:

list_deal_line_items
~~~~~~~~~~~~~~~~~~~~

GET /dsp/inventory/deals/{dealId}/lineItems -- getDealLineItemsDspDeals

Retrieves the line items associated with a specific deal.

.. automethod:: ad_api.api.dsp.deals.DspDeals.list_deal_line_items
   :noindex:

.. _dsp-deals-deal-exchanges-tag:

Deal Exchanges
--------------

Endpoints para listar exchanges integrados.

.. _dsp-deals-list-deal-exchanges:

list_deal_exchanges
~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/deals/exchanges/list -- listDealsExchangesDspDeals

Retrieves a list of exchanges that offer deal inventory.

.. automethod:: ad_api.api.dsp.deals.DspDeals.list_deal_exchanges
   :noindex:

.. _dsp-deals-deal-inferred-attributes-tag:

Deal Inferred Attributes
------------------------

Endpoints para recuperar atributos inferidos direccionales de deals (tag vendor: **Deal-Inferred-Attributes** - 3 operaciones).

.. _dsp-deals-get-deal-inferred-attributes:

get_deal_inferred_attributes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /dsp/inventory/deals/{dealId}/inferredAttributes -- dealInferredAttributes

Retrieves inferred directional attributes for a specific deal (devices, environments, locations, media types).

.. automethod:: ad_api.api.dsp.deals.DspDeals.get_deal_inferred_attributes
   :noindex:

.. _dsp-deals-list-inferred-attributes:

list_inferred_attributes
~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/deals/inferredAttributes/list -- listDealsInferredAttributes

Retrieves inferred directional attributes for multiple deals (top 3 by bid request frequency).

.. automethod:: ad_api.api.dsp.deals.DspDeals.list_inferred_attributes
   :noindex:

.. _dsp-deals-list-deal-supply-sellers-inferred:

list_deal_supply_sellers
~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/deals/{dealId}/inferredAttributes/supplySellers/list -- dealListInferredSupplySellers

Retrieves inferred directional supply seller attributes for a specific deal.

.. automethod:: ad_api.api.dsp.deals.DspDeals.list_deal_supply_sellers
   :noindex:

.. note::
   Implementado en python-amazon-ad-api v2.6.6+ (issue `#345 <https://github.com/denisneuf/python-amazon-ad-api/issues/345>`_).
   Operation ID vendor: ``dealListInferredSupplySellers``.

.. _dsp-deals-deal-performance-tag:

Deal Performance
----------------

Endpoints para consultar performance de deals.

.. _dsp-deals-list-deal-performance:

list_deal_performance
~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventory/deals/performance/list -- listDealsPerformanceDspDeals

Retrieves performance metrics for deals.

.. automethod:: ad_api.api.dsp.deals.DspDeals.list_deal_performance
   :noindex:

.. _dsp-deals-discovery-tag:

Discovery
---------

Endpoint para descubrimiento de deals elegibles para ad groups (tag vendor: **Discovery** - 1 operación).

.. _dsp-deals-list-inventory-source-deals:

list_inventory_source_deals
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventorySourceDeals/list -- listCMInventoryDiscoveryDeals

Retrieves deals that are eligible for an ad group to target.
Usa media type ``application/vnd.dspinventorysourcedeals.v1+json`` (diferente del resto: ``application/vnd.deals.v1+json``).

.. automethod:: ad_api.api.dsp.deals.DspDeals.list_inventory_source_deals
   :noindex: