AdvertiserAccounts API
======================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-advertiseraccounts
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLAdvertiserAccountsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLAdvertiserAccountsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.advertiser_accounts.AdvertiserAccounts``

Advertiser account operations.

The contract requires only the ``Amazon-Ads-ClientId`` header; it
declares no AccountId and no Scope. The methods carry no ``headers=``
marking and take no ``account_id`` argument.

.. autoclass:: ad_api.api.v1.advertiser_accounts.AdvertiserAccounts
   :noindex:
   :no-members:

.. _v1-advertiser-accounts-create-advertiser-accounts:

create_advertiser_accounts
--------------------------

POST /adsApi/v1/create/advertiserAccounts -- CreateAdvertiserAccount

.. automethod:: ad_api.api.v1.advertiser_accounts.AdvertiserAccounts.create_advertiser_accounts
   :noindex:

.. _v1-advertiser-accounts-query-advertiser-accounts:

query_advertiser_accounts
-------------------------

POST /adsApi/v1/query/advertiserAccounts -- QueryAdvertiserAccount

.. automethod:: ad_api.api.v1.advertiser_accounts.AdvertiserAccounts.query_advertiser_accounts
   :noindex:

.. _v1-advertiser-accounts-update-advertiser-accounts:

update_advertiser_accounts
--------------------------

POST /adsApi/v1/update/advertiserAccounts -- UpdateAdvertiserAccount

.. automethod:: ad_api.api.v1.advertiser_accounts.AdvertiserAccounts.update_advertiser_accounts
   :noindex:
