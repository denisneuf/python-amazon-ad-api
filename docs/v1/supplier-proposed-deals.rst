SupplierProposedDeals API
=========================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-supplierproposeddeals
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSupplierProposedDealsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSupplierProposedDealsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.supplier_proposed_deals.SupplierProposedDeals``

Supplier proposed deals: create, query and update.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
routes are marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.supplier_proposed_deals.SupplierProposedDeals
   :noindex:
   :no-members:

.. _v1-supplier-proposed-deals-create-supplier-proposed-deals:

create_supplier_proposed_deals
------------------------------

POST /adsApi/v1/create/supplierProposedDeals -- CreateSupplierProposedDeal

.. automethod:: ad_api.api.v1.supplier_proposed_deals.SupplierProposedDeals.create_supplier_proposed_deals
   :noindex:

.. _v1-supplier-proposed-deals-query-supplier-proposed-deals:

query_supplier_proposed_deals
-----------------------------

POST /adsApi/v1/query/supplierProposedDeals -- QuerySupplierProposedDeal

.. automethod:: ad_api.api.v1.supplier_proposed_deals.SupplierProposedDeals.query_supplier_proposed_deals
   :noindex:

.. _v1-supplier-proposed-deals-update-supplier-proposed-deals:

update_supplier_proposed_deals
------------------------------

POST /adsApi/v1/update/supplierProposedDeals -- UpdateSupplierProposedDeal

.. automethod:: ad_api.api.v1.supplier_proposed_deals.SupplierProposedDeals.update_supplier_proposed_deals
   :noindex:
