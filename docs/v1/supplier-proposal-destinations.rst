SupplierProposalDestinations API
================================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-supplierproposaldestinations
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSupplierProposalDestinationsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSupplierProposalDestinationsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.supplier_proposal_destinations.SupplierProposalDestinations``

Supplier proposal destinations: query.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
routes are marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.supplier_proposal_destinations.SupplierProposalDestinations
   :noindex:
   :no-members:

.. _v1-supplier-proposal-destinations-query-supplier-proposal-destinations:

query_supplier_proposal_destinations
------------------------------------

POST /adsApi/v1/query/supplierProposalDestinations -- QuerySupplierProposalDestination

.. automethod:: ad_api.api.v1.supplier_proposal_destinations.SupplierProposalDestinations.query_supplier_proposal_destinations
   :noindex:
