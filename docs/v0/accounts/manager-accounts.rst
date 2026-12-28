Manager Accounts
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/reference/1-0/managerAccount
    * - **Specification**
      - https://dtrnk0o2zy01c.cloudfront.net/openapi/en-us/dest/ManagerAccount_prod_3p.json
    * - **Class**
      - ``ad_api.api.ManagerAccounts``

A Manager Account lets you manage a group of Amazon Advertising accounts.

.. autoclass:: ad_api.api.ManagerAccounts
   :noindex:
   :no-members:

.. _manager-accounts-list-manager-accounts:

list_manager_accounts
---------------------

GET /managerAccounts -- getManagerAccountsForUser

Returns all manager accounts that a given Amazon Ads user has access to.

.. automethod:: ad_api.api.ManagerAccounts.list_manager_accounts
   :noindex:

.. _manager-accounts-create-manager-account:

create_manager_account
----------------------

POST /managerAccounts -- createManagerAccount

Creates a new Amazon Advertising Manager account.

.. automethod:: ad_api.api.ManagerAccounts.create_manager_account
   :noindex:

.. _manager-accounts-associate-manager-accounts:

associate_manager_accounts
--------------------------

POST /managerAccounts/{managerAccountId}/associate -- LinkAdvertisingAccountsToManagerAccountPublicAPI

Link Amazon Advertising accounts or advertisers with a Manager Account.

.. automethod:: ad_api.api.ManagerAccounts.associate_manager_accounts
   :noindex:

.. _manager-accounts-disassociate-manager-accounts:

disassociate_manager_accounts
-----------------------------

POST /managerAccounts/{managerAccountId}/disassociate -- UnlinkAdvertisingAccountsToManagerAccountPublicAPI

Unlink Amazon Advertising accounts or advertisers with a Manager Account.

.. automethod:: ad_api.api.ManagerAccounts.disassociate_manager_accounts
   :noindex:
