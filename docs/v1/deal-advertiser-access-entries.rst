DealAdvertiserAccessEntries API
===============================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-dealadvertiseraccessentries
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLDealAdvertiserAccessEntriesContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLDealAdvertiserAccessEntriesContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.deal_advertiser_access_entries.DealAdvertiserAccessEntries``

Deal advertiser access entries: create, delete and query.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
``Amazon-Ads-ClientId`` as required, with no Scope, so the
routes are marked AccountId only. Tested on 2026-12-28: the
probe answered 401, a permissions answer, not evidence
against the AccountId-only mark, but no 200 yet either.

.. autoclass:: ad_api.api.v1.deal_advertiser_access_entries.DealAdvertiserAccessEntries
   :noindex:
   :no-members:

.. _v1-deal-advertiser-access-entries-create:

create_deal_advertiser_access_entries
-------------------------------------

POST /adsApi/v1/create/dealAdvertiserAccessEntries -- CreateDealAdvertiserAccessEntry

.. automethod:: ad_api.api.v1.deal_advertiser_access_entries.DealAdvertiserAccessEntries.create_deal_advertiser_access_entries
   :noindex:

.. _v1-deal-advertiser-access-entries-delete:

delete_deal_advertiser_access_entries
-------------------------------------

POST /adsApi/v1/delete/dealAdvertiserAccessEntries -- DeleteDealAdvertiserAccessEntry

.. automethod:: ad_api.api.v1.deal_advertiser_access_entries.DealAdvertiserAccessEntries.delete_deal_advertiser_access_entries
   :noindex:

.. _v1-deal-advertiser-access-entries-query:

query_deal_advertiser_access_entries
------------------------------------

POST /adsApi/v1/query/dealAdvertiserAccessEntries -- QueryDealAdvertiserAccessEntry

.. automethod:: ad_api.api.v1.deal_advertiser_access_entries.DealAdvertiserAccessEntries.query_deal_advertiser_access_entries
   :noindex:
