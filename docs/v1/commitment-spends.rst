CommitmentSpends API
====================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-commitmentspends
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLCommitmentSpendsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLCommitmentSpendsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.commitment_spends.CommitmentSpends``

Commitment spend: retrieve.

Headers: the contract declares only ``Amazon-Ads-ClientId``
as required, with no identity header, but in practice the
route asks for a profile, so it is marked Scope + AccountId
and ``selector=`` decides. Tested on 2026-12-28: with Scope
it answered 404, a business response; with AccountId it
answered 400, profile required. Use
``selector='profile_id'``.

.. autoclass:: ad_api.api.v1.commitment_spends.CommitmentSpends
   :noindex:
   :no-members:

.. _v1-commitment-spends-retrieve-commitment-spends:

retrieve_commitment_spends
--------------------------

POST /adsApi/v1/retrieve/commitmentSpends -- RetrieveCommitmentSpend

.. automethod:: ad_api.api.v1.commitment_spends.CommitmentSpends.retrieve_commitment_spends
   :noindex:
