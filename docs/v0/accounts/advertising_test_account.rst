Test accounts
=============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/test-accounts/openapi
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdvertisingTestAccount_prod_3p.json
    * - **Class**
      - ``ad_api.api.AdvertisingTestAccount``

Test Accounts API allows you to create and manage test accounts for Amazon Advertising.

.. autoclass:: ad_api.api.AdvertisingTestAccount
   :noindex:
   :no-members:

.. _advertising-test-account-get-test-account-information-section:

Get test account information
----------------------------

.. _advertising-test-account-get-test-account:

get_test_account
~~~~~~~~~~~~~~~~

GET /testAccounts -- GetAccountInformation

Returns a specific test account by its request identifier.

.. automethod:: ad_api.api.AdvertisingTestAccount.get_test_account
   :noindex:

.. _advertising-test-account-create-test-account-section:

Create test account
-------------------

.. _advertising-test-account-create-test-account:

create_test_account
~~~~~~~~~~~~~~~~~~~

POST /testAccounts -- createAccount

Creates a new test account.

.. automethod:: ad_api.api.AdvertisingTestAccount.create_test_account
   :noindex:
