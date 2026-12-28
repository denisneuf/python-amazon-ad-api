SupplierProposedDealForecasts API
=================================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-supplierproposeddealforecasts
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSupplierProposedDealForecastsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSupplierProposedDealForecastsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.supplier_proposed_deal_forecasts.SupplierProposedDealForecasts``

Supplier proposed deal forecasts: create.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
routes are marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.supplier_proposed_deal_forecasts.SupplierProposedDealForecasts
   :noindex:
   :no-members:

.. _v1-supplier-proposed-deal-forecasts-create-supplier-proposed-deal-forecasts:

create_supplier_proposed_deal_forecasts
---------------------------------------

POST /adsApi/v1/create/supplierProposedDealForecasts -- CreateSupplierProposedDealForecast

.. automethod:: ad_api.api.v1.supplier_proposed_deal_forecasts.SupplierProposedDealForecasts.create_supplier_proposed_deal_forecasts
   :noindex:
