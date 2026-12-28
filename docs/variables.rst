Environment Variables
=====================

.. list-table::
   :header-rows: 1

   * - Environment variable
     - Description
   * - ``AD_API_REFRESH_TOKEN``
     - The refresh token obtained via authorization.
   * - ``AD_API_CLIENT_ID``
     - Your Login with Amazon app id.
   * - ``AD_API_CLIENT_SECRET``
     - Your Login with Amazon client secret.
   * - ``AD_API_PROFILE_ID``
     - Your profile id, sent as ``Amazon-Advertising-API-Scope``.
   * - ``AD_API_DEFAULT_MARKETPLACE``
     - Marketplace used when the client is built without one. One of
       ``NA``, ``EU``, ``FE``; defaults to ``EU``.
   * - ``AD_API_AUTH_CACHE_SIZE``
     - Entries kept in each access-token cache; 10 by default.

The three OAuth values are read together: if any of them is missing, none
of the environment credentials is used and the client falls back to
``credentials.yml`` (see :doc:`credentials` for the full order).

.. code-block:: python

    import os

    os.environ.setdefault('AD_API_REFRESH_TOKEN', 'your-refresh-token')
    os.environ.setdefault('AD_API_CLIENT_ID', 'your-client-id')
    os.environ.setdefault('AD_API_CLIENT_SECRET', 'your-client-secret')
    os.environ.setdefault('AD_API_PROFILE_ID', 'your-profile-id')

.. note::

    ``AD_API_ACCOUNT_ID`` and ``AD_API_MANAGER_ACCOUNT_ID`` are not read:
    the environment source only carries the profile id. Use
    ``credentials.yml`` or a dict in code when a call needs an account or a
    manager header.

Choosing the marketplace
------------------------

Without a marketplace the client points at the EU host.
``AD_API_DEFAULT_MARKETPLACE`` changes that for every call, or pass
``marketplace=`` to a single client (see :doc:`usage`):

.. code-block:: bash

    export AD_API_DEFAULT_MARKETPLACE=NA

Token cache
-----------

Access tokens are held in in-process caches, so a script that makes many
calls does not request a new token for each one. Two caches are kept — one
for tokens obtained with the scopes a call asks for, one for grantless
tokens — and ``AD_API_AUTH_CACHE_SIZE`` sets how many entries each keeps
(10 by default). An entry lives 3200 seconds, a little under the hour an
access token lasts; the lifetime is not configurable. One long-running
process serving several accounts is the case where raising the size
matters.
