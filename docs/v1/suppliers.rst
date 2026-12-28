Suppliers API
=============

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-suppliers
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSuppliersContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSuppliersContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.suppliers.Suppliers``

Suppliers: query.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
routes are marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.suppliers.Suppliers
   :noindex:
   :no-members:

.. _v1-suppliers-query-suppliers:

query_suppliers
---------------

POST /adsApi/v1/query/suppliers -- QuerySupplier

.. automethod:: ad_api.api.v1.suppliers.Suppliers.query_suppliers
   :noindex:
