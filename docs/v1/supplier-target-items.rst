SupplierTargetItems API
=======================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-suppliertargetitems
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSupplierTargetItemsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSupplierTargetItemsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.supplier_target_items.SupplierTargetItems``

Supplier target items: query.

Headers: marked AccountId only, as the contract declares
``Amazon-Ads-AccountId`` and ``Amazon-Ads-ClientId`` as
required, with no Scope. No group test is recorded yet.

.. autoclass:: ad_api.api.v1.supplier_target_items.SupplierTargetItems
   :noindex:
   :no-members:

.. _v1-supplier-target-items-query-supplier-target-items:

query_supplier_target_items
---------------------------

POST /adsApi/v1/query/supplierTargetItems -- QuerySupplierTargetItem

.. automethod:: ad_api.api.v1.supplier_target_items.SupplierTargetItems.query_supplier_target_items
   :noindex:
