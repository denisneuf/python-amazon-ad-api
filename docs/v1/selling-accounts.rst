SellingAccounts API
===================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-sellingaccounts
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSellingAccountsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSellingAccountsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.selling_accounts.SellingAccounts``

Selling accounts: query.

Headers: no identity header (``headers=[]``). The contract declares only
``Amazon-Ads-ClientId`` as required, so no Scope, AccountId or Manager-
Account travels, even if the credentials carry them. Tested on
2026-12-28: the query answered 200 with an account carrying profile,
account and manager identifiers and with a Scope-only account.

.. autoclass:: ad_api.api.v1.selling_accounts.SellingAccounts
   :noindex:
   :no-members:

.. _v1-selling-accounts-query-selling-accounts:

query_selling_accounts
----------------------

POST /adsApi/v1/query/sellingAccounts -- QuerySellingAccount

.. automethod:: ad_api.api.v1.selling_accounts.SellingAccounts.query_selling_accounts
   :noindex:
