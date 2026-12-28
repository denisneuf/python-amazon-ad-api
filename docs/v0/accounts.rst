Accounts
========

Advertising accounts, profiles, manager accounts, test accounts, user
invitations and permissions, and DSP advertisers.

.. list-table::
   :header-rows: 1
   :widths: 28 47 25

   * - Page
     - Description
     - Class
   * - :doc:`Account management (beta) <accounts/account_management>`
     - Public API for managing advertising accounts.
     - ``ad_api.api.Account``
   * - :doc:`Profiles <accounts/profiles>`
     - Profiles API allows you to retrieve information about Amazon
       Advertising profiles.
     - ``ad_api.api.Profiles``
   * - :doc:`Manager accounts <accounts/manager-accounts>`
     - A Manager Account lets you manage a group of Amazon Advertising
       accounts.
     - ``ad_api.api.ManagerAccounts``
   * - :doc:`Test accounts <accounts/advertising_test_account>`
     - Test Accounts API allows you to create and manage test accounts for
       Amazon Advertising.
     - ``ad_api.api.AdvertisingTestAccount``
   * - :doc:`User invitations <accounts/advertising_invitations>`
     - Manage invitations for advertising accounts.
     - ``ad_api.api.AdvertisingInvitations``
   * - :doc:`User permissions <accounts/advertising_user_permissions>`
     - Authorization and Permission management for your Amazon Ads Accounts.
     - ``ad_api.api.AdvertisingUserPermissions``
   * - :doc:`DSP Advertiser Accounts <accounts/dsp_advertiser>`
     - Retrieve information of DSP advertisers.
     - ``ad_api.api.dsp.DspAdvertiser``

.. toctree::
   :hidden:
   :maxdepth: 2

   Account management (beta) <accounts/account_management>
   accounts/profiles
   Manager accounts <accounts/manager-accounts>
   accounts/advertising_test_account
   accounts/advertising_invitations
   accounts/advertising_user_permissions
   DSP Advertiser Accounts <accounts/dsp_advertiser>
