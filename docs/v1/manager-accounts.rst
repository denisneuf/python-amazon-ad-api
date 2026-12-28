ManagerAccounts API
===================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-manageraccounts
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLManagerAccountsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLManagerAccountsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.manager_accounts.ManagerAccounts``

Manager accounts: create, query and update.

Headers: no identity header (``headers=[]``). The contract declares only
``Amazon-Ads-ClientId`` as required, so no Scope, AccountId or Manager-
Account travels, even if the credentials carry them. Tested on
2026-12-28: the query answered 200 with an account carrying profile,
account and manager identifiers and with a Scope-only account.

.. autoclass:: ad_api.api.v1.manager_accounts.ManagerAccounts
   :noindex:
   :no-members:

.. _v1-manager-accounts-create-manager-accounts:

create_manager_accounts
-----------------------

POST /adsApi/v1/create/managerAccounts -- CreateManagerAccount

.. automethod:: ad_api.api.v1.manager_accounts.ManagerAccounts.create_manager_accounts
   :noindex:

.. _v1-manager-accounts-query-manager-accounts:

query_manager_accounts
----------------------

POST /adsApi/v1/query/managerAccounts -- QueryManagerAccount

.. automethod:: ad_api.api.v1.manager_accounts.ManagerAccounts.query_manager_accounts
   :noindex:

.. _v1-manager-accounts-update-manager-accounts:

update_manager_accounts
-----------------------

POST /adsApi/v1/update/managerAccounts -- UpdateManagerAccount

.. automethod:: ad_api.api.v1.manager_accounts.ManagerAccounts.update_manager_accounts
   :noindex:
