Config File
===========

A ``credentials.yml`` file holds several accounts at once, which is the
convenient way to keep one profile per marketplace and switch from code
with ``account=``. The file is parsed by
`confuse <https://confuse.readthedocs.io/en/latest/usage.html#search-paths>`_
and looked for in its config directory for ``python-ad-api``:

.. code-block:: text

    macOS and other Unix: ~/.config/python-ad-api/credentials.yml
    Windows: %APPDATA%\python-ad-api\credentials.yml
             (APPDATA falls back to %HOME%\AppData\Roaming if undefined)

.. code-block:: yaml

    version: '1.0'

    default:
      refresh_token: 'your-refresh-token'
      client_id: 'your-client-id'
      client_secret: 'your-client-secret'
      profile_id: 'your-profile-id'
      account_id: 'your-advertiser-account-id'
      manager_account_id: 'your-manager-account-id'

    another_account:
      refresh_token: 'other-refresh-token'
      client_id: 'other-client-id'
      client_secret: 'other-client-secret'
      profile_id: 'other-profile-id'

Only the OAuth trio (``refresh_token``, ``client_id``, ``client_secret``)
is required. The three identifiers are optional and independent: carry the
ones your account has. With no ``account=`` the client uses ``default``:

.. code-block:: python

    from ad_api.api import ads_api_v1
    from ad_api.base import Marketplaces

    ads_api_v1.Campaigns().query_campaigns(body={...})
    ads_api_v1.Campaigns(account="another_account",
                         marketplace=Marketplaces.NA).query_campaigns(body={...})

Identifiers and route headers
-----------------------------

Every request sends at most one identity header, and each route declares
the ones it takes; the client sends only those. The full picture, route by
route, is in :doc:`credential-headers`.

.. list-table::
   :header-rows: 1

   * - credentials.yml key
     - Header
     - Scope of the answer
   * - ``profile_id``
     - ``Amazon-Advertising-API-Scope``
     - one marketplace
   * - ``account_id``
     - ``Amazon-Ads-AccountId``
     - every marketplace
   * - ``manager_account_id``
     - ``Amazon-Advertising-API-Manager-Account``
     - the accounts of a manager

When the credentials hold a single identifier there is nothing to choose:
the client sends that one, so an account with only ``profile_id`` needs no
change. When a route accepts several of the identifiers the account
holds, the call has to say which answer it wants, through ``selector=`` —
the same billing query returns one marketplace for the scope and every
marketplace for the account:

.. code-block:: python

    from ad_api.api import Billing

    api = Billing(account="another_account")

    api.invoice_summaries(body={}, selector="profile_id")           # one marketplace
    api.invoice_summaries(body={}, selector="account_id")           # all of them
    api.invoice_summaries(body={}, selector="manager_account_id")   # via the manager

Routes that need no identifier
------------------------------

Some routes answer with the token alone: the ones that list the
identifiers themselves. ``Profiles.list_profiles`` and the v1
``AdvertiserAccounts.query_advertiser_accounts`` work with no identifier
in the entry, which makes them the place to start on a new account. They
are marked with an empty header list, so the client drops every identity
header even when the credentials carry one.

Errors that name what is missing
--------------------------------

Two exceptions replace the silent request that used to leave without a
header, and both are raised before anything is sent:

* ``MissingEndpointHeader`` — the route needs an identifier the account
  does not hold. The message names the route, the header, the
  ``credentials.yml`` key that would satisfy it and which identifiers the
  account does hold. The same exception covers a ``selector=`` naming an
  identifier the route does not accept.
* ``AmbiguousEndpointHeader`` — the route accepts several identifiers,
  the account holds more than one of them and the call did not pick. The
  message lists the exact ``selector=`` values to choose from.
