SupplierAdProductPrices API
===========================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-supplieradproductprices
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSupplierAdProductPricesContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSupplierAdProductPricesContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.supplier_ad_product_prices.SupplierAdProductPrices``

Supplier ad product prices: create.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
routes are marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.supplier_ad_product_prices.SupplierAdProductPrices
   :noindex:
   :no-members:

.. _v1-supplier-ad-product-prices-create-supplier-ad-product-prices:

create_supplier_ad_product_prices
---------------------------------

POST /adsApi/v1/create/supplierAdProductPrices -- CreateSupplierAdProductPrice

.. automethod:: ad_api.api.v1.supplier_ad_product_prices.SupplierAdProductPrices.create_supplier_ad_product_prices
   :noindex:
