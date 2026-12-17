Media Planning
===============

Planning tools: build a plan from the catalogues, forecast its reach and its
performance, and read the reach curves of past campaigns.

.. list-table::
    :header-rows: 1
    :widths: 46 14

    * - Page
      - In this library
    * - :doc:`Plan management (closed beta) <../api/plan_management>`
      - yes
    * - :doc:`Reach and performance forecasting <../api/forecast>`
      - yes
    * - :doc:`Historic reach <../api/historic_reach>`
      - yes

.. toctree::
    :maxdepth: 1
    :hidden:

    Plan management (closed beta) <../api/plan_management>
    Reach and performance forecasting <../api/forecast>
    Historic reach <../api/historic_reach>

**Closed beta is not retired.** *Plan management* answers ``401 Unauthorized
exception while handling 3P Request: Unauthorized`` to this account because it
is not in the beta, not because the routes are gone. Accounts with access get
the thirty-five routes under ``/mediaPlan/v1``.
