SupplierProposals API
=====================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-supplierproposals
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSupplierProposalsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSupplierProposalsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.supplier_proposals.SupplierProposals``

Supplier proposals: create, query and update.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
routes are marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.supplier_proposals.SupplierProposals
   :noindex:
   :no-members:

.. _v1-supplier-proposals-create-supplier-proposals:

create_supplier_proposals
-------------------------

POST /adsApi/v1/create/supplierProposals -- CreateSupplierProposal

.. automethod:: ad_api.api.v1.supplier_proposals.SupplierProposals.create_supplier_proposals
   :noindex:

.. _v1-supplier-proposals-query-supplier-proposals:

query_supplier_proposals
------------------------

POST /adsApi/v1/query/supplierProposals -- QuerySupplierProposal

.. automethod:: ad_api.api.v1.supplier_proposals.SupplierProposals.query_supplier_proposals
   :noindex:

.. _v1-supplier-proposals-update-supplier-proposals:

update_supplier_proposals
-------------------------

POST /adsApi/v1/update/supplierProposals -- UpdateSupplierProposal

.. automethod:: ad_api.api.v1.supplier_proposals.SupplierProposals.update_supplier_proposals
   :noindex:
