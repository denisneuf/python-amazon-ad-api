Advertising Accounts
====================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/account-management
    * - **Specification**
      - https://dtrnk0o2zy01c.cloudfront.net/openapi/en-us/dest/AdvertisingAccounts_prod_3p.json
    * - **Class**
      - ``ad_api.api.Account``

Public API for managing advertising accounts.

.. autoclass:: ad_api.api.Account
   :noindex:
   :no-members:

.. _account-management-account:

Account
-------

.. _account-management-create-account:

create_account
~~~~~~~~~~~~~~

POST /adsAccounts -- RegisterAdsAccount

Create a new advertising account tied to a specific Amazon vendor, seller or author, or to a business who does not sell on Amazon.

.. automethod:: ad_api.api.Account.create_account
   :noindex:

.. _account-management-list-accounts:

list_accounts
~~~~~~~~~~~~~

POST /adsAccounts/list -- ListAdsAccounts

List all advertising accounts for the user associated with the access token.

.. automethod:: ad_api.api.Account.list_accounts
   :noindex:

.. _account-management-get-account:

get_account
~~~~~~~~~~~

GET /adsAccounts/{advertisingAccountId} -- GetAccount

Request attributes of a given advertising account.

.. automethod:: ad_api.api.Account.get_account
   :noindex:

.. _account-management-terms-token:

Terms Token
-----------

.. _account-management-create-terms-token:

create_terms_token
~~~~~~~~~~~~~~~~~~

POST /termsTokens -- CreateTermsToken

Create a new UUID terms token for the customer to accept advertising terms.

.. automethod:: ad_api.api.Account.create_terms_token
   :noindex:

.. _account-management-get-terms-token:

get_terms_token
~~~~~~~~~~~~~~~

GET /termsTokens/{termsToken} -- GetTermsToken

Get the terms token status for the customer.

.. automethod:: ad_api.api.Account.get_terms_token
   :noindex:
