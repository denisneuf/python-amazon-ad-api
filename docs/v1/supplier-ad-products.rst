SupplierAdProducts API
======================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-supplieradproducts
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSupplierAdProductsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSupplierAdProductsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.supplier_ad_products.SupplierAdProducts``

Supplier ad products: query.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
routes are marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.supplier_ad_products.SupplierAdProducts
   :noindex:
   :no-members:

.. _v1-supplier-ad-products-query-supplier-ad-products:

query_supplier_ad_products
--------------------------

POST /adsApi/v1/query/supplierAdProducts -- QuerySupplierAdProduct

.. automethod:: ad_api.api.v1.supplier_ad_products.SupplierAdProducts.query_supplier_ad_products
   :noindex:
