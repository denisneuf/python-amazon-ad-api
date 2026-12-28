DealAdvertiserAccesses API
==========================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-dealadvertiseraccesses
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLDealAdvertiserAccessesContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLDealAdvertiserAccessesContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.deal_advertiser_accesses.DealAdvertiserAccesses``

Deal advertiser accesses: create, delete and retrieve.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
``Amazon-Ads-ClientId`` as required, with no Scope, so the
routes are marked AccountId only. Tested on 2026-12-28: the
probe answered 401, a permissions answer, not evidence
against the AccountId-only mark, but no 200 yet either.

.. autoclass:: ad_api.api.v1.deal_advertiser_accesses.DealAdvertiserAccesses
   :noindex:
   :no-members:

.. _v1-deal-advertiser-accesses-create:

create_deal_advertiser_accesses
-------------------------------

POST /adsApi/v1/create/dealAdvertiserAccesses -- CreateDealAdvertiserAccess

.. automethod:: ad_api.api.v1.deal_advertiser_accesses.DealAdvertiserAccesses.create_deal_advertiser_accesses
   :noindex:

.. _v1-deal-advertiser-accesses-delete:

delete_deal_advertiser_accesses
-------------------------------

POST /adsApi/v1/delete/dealAdvertiserAccesses -- DeleteDealAdvertiserAccess

.. automethod:: ad_api.api.v1.deal_advertiser_accesses.DealAdvertiserAccesses.delete_deal_advertiser_accesses
   :noindex:

.. _v1-deal-advertiser-accesses-retrieve:

retrieve_deal_advertiser_accesses
---------------------------------

POST /adsApi/v1/retrieve/dealAdvertiserAccesses -- RetrieveDealAdvertiserAccess

.. automethod:: ad_api.api.v1.deal_advertiser_accesses.DealAdvertiserAccesses.retrieve_deal_advertiser_accesses
   :noindex:
