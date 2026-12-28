Commitments API
===============

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-commitments
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLCommitmentsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLCommitmentsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.commitments.Commitments``

Commitments: list, create, query, retrieve and update.

Headers: the contract declares only ``Amazon-Ads-ClientId``
as required, with no identity header except on create,
which also declares the manager variant
``Amazon-Ads-Manager-AccountId`` and Scope as optional,
but in practice the routes ask for a profile, so they are
marked Scope + AccountId and ``selector=`` decides. Tested
on 2026-12-28: with Scope it answered 200; with AccountId
it answered 400, profile required. Use
``selector='profile_id'``.

.. autoclass:: ad_api.api.v1.commitments.Commitments
   :noindex:
   :no-members:

.. _v1-commitments-list-commitments:

list_commitments
----------------

GET /adsApi/v1/commitments -- ListCommitment

.. automethod:: ad_api.api.v1.commitments.Commitments.list_commitments
   :noindex:

.. _v1-commitments-create-commitments:

create_commitments
------------------

POST /adsApi/v1/create/commitments -- CreateCommitment

.. automethod:: ad_api.api.v1.commitments.Commitments.create_commitments
   :noindex:

.. _v1-commitments-query-commitments:

query_commitments
-----------------

POST /adsApi/v1/query/commitments -- QueryCommitment

.. automethod:: ad_api.api.v1.commitments.Commitments.query_commitments
   :noindex:

.. _v1-commitments-retrieve-commitments:

retrieve_commitments
--------------------

POST /adsApi/v1/retrieve/commitments -- RetrieveCommitment

.. automethod:: ad_api.api.v1.commitments.Commitments.retrieve_commitments
   :noindex:

.. _v1-commitments-update-commitments:

update_commitments
------------------

POST /adsApi/v1/update/commitments -- UpdateCommitment

.. automethod:: ad_api.api.v1.commitments.Commitments.update_commitments
   :noindex:
