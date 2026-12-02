Media Planning
===============

Planning tools: browse the catalogs a plan is built from, and forecast the reach
and the performance of a plan before spending on it.

.. list-table::
    :header-rows: 1
    :widths: 46 14

    * - Page
      - In this library
    * - :doc:`Reach and performance forecasting <../api/forecast>`
      - yes
    * - Plan management (closed beta)
      - no
    * - Historic reach
      - no

.. toctree::
    :maxdepth: 1
    :hidden:

    Reach and performance forecasting <../api/forecast>

The other two are listed here and not implemented:

- **Plan management (closed beta)**: 35 routes under ``/mediaPlan/v1``,
  ``MediaPlanningAPI_prod_3p.json``. Closed beta, and the account tested answers
  ``401`` with ``Unauthorized exception while handling 3P Request:
  Unauthorized``. Restricted access, not a retired API.
- **Historic reach**: 5 routes, ``MediaInsightsHub_prod_3p.json``, under
  ``/mediaPlan/v2`` and ``/mediaPlan/historicalReachCurves``. The same account
  answers ``401``: ``Customer ... does not have access to profile ... for
  advertiser ... and entity ... Missing rights: null``.

Both need access granted on the account before there is anything to implement.
