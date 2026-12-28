Credentials
===========

Credentials can reach the client three ways. When more than one source is
present, the order is fixed: a dict in code wins over the ``AD_API_*``
environment variables, and those win over ``credentials.yml``. The
environment source only counts when its three OAuth values are all set;
otherwise the client falls back to the config file.

.. list-table::
   :header-rows: 1

   * - Page
     - Description
   * - :doc:`config`
     - ``credentials.yml`` with several accounts, the identifiers each
       account can carry and how ``selector=`` picks between them.
   * - :doc:`variables`
     - The ``AD_API_*`` environment variables, the default marketplace and
       the access-token cache.
   * - :doc:`code`
     - A credentials dict passed straight to the client.
   * - :doc:`credential-headers`
     - Which identity header each route sends, and the cases where the
       service behaves differently from its contract.

.. toctree::
   :hidden:
   :maxdepth: 1

   config
   variables
   code
   credential-headers
