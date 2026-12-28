SupplierProposedDealHistoricalVersions API
==========================================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-supplierproposeddealhistoricalversions
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSupplierProposedDealHistoricalVersionsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSupplierProposedDealHistoricalVersionsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.supplier_proposed_deal_historical_versions.SupplierProposedDealHistoricalVersions``

Supplier proposed deal historical versions: query.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
routes are marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.supplier_proposed_deal_historical_versions.SupplierProposedDealHistoricalVersions
   :noindex:
   :no-members:

.. _v1-supplier-proposed-deal-historical-versions-query-supplier-proposed-deal-historical-versions:

query_supplier_proposed_deal_historical_versions
------------------------------------------------

POST /adsApi/v1/query/supplierProposedDealHistoricalVersions -- QuerySupplierProposedDealHistoricalVersion

.. automethod:: ad_api.api.v1.supplier_proposed_deal_historical_versions.SupplierProposedDealHistoricalVersions.query_supplier_proposed_deal_historical_versions
   :noindex:
