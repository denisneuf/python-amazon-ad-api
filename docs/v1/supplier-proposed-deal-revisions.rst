SupplierProposedDealRevisions API
=================================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-supplierproposeddealrevisions
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSupplierProposedDealRevisionsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSupplierProposedDealRevisionsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.supplier_proposed_deal_revisions.SupplierProposedDealRevisions``

Supplier proposed deal revisions: create and update.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
routes are marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.supplier_proposed_deal_revisions.SupplierProposedDealRevisions
   :noindex:
   :no-members:

.. _v1-supplier-proposed-deal-revisions-create-supplier-proposed-deal-revisions:

create_supplier_proposed_deal_revisions
---------------------------------------

POST /adsApi/v1/create/supplierProposedDealRevisions -- CreateSupplierProposedDealRevision

.. automethod:: ad_api.api.v1.supplier_proposed_deal_revisions.SupplierProposedDealRevisions.create_supplier_proposed_deal_revisions
   :noindex:

.. _v1-supplier-proposed-deal-revisions-update-supplier-proposed-deal-revisions:

update_supplier_proposed_deal_revisions
---------------------------------------

POST /adsApi/v1/update/supplierProposedDealRevisions -- UpdateSupplierProposedDealRevision

.. automethod:: ad_api.api.v1.supplier_proposed_deal_revisions.SupplierProposedDealRevisions.update_supplier_proposed_deal_revisions
   :noindex:
