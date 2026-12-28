SupplierPublishers API
======================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-supplierpublishers
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSupplierPublishersContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSupplierPublishersContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.supplier_publishers.SupplierPublishers``

Supplier publishers: query.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
routes are marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.supplier_publishers.SupplierPublishers
   :noindex:
   :no-members:

.. _v1-supplier-publishers-query-supplier-publishers:

query_supplier_publishers
-------------------------

POST /adsApi/v1/query/supplierPublishers -- QuerySupplierPublisher

.. automethod:: ad_api.api.v1.supplier_publishers.SupplierPublishers.query_supplier_publishers
   :noindex:
