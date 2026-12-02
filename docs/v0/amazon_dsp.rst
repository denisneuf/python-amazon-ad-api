Amazon DSP
==========

Campaign management, Discovery, Creative management, Deal management, Audiences,
Seats, and the first-level entries that sit beside them.

.. list-table::
    :header-rows: 1
    :widths: 46 14

    * - Page
      - In this library
    * - Campaign management
      - no
    * - Discovery
      - no
    * - Creative management
      - no
    * - Deal management
      - no
    * - :doc:`Audiences <amazon_dsp/audiences>`
      - yes
    * - Seats
      - no
    * - :doc:`Performance+ insights (beta) <../api/dsp_campaign_insights>`
      - yes

.. toctree::
    :maxdepth: 1
    :hidden:

    Audiences <amazon_dsp/audiences>
    Performance+ insights (beta) <../api/dsp_campaign_insights>

No DSP family can be tested here: the account has no DSP entity, so every route
answers as if the caller had no access. The code follows each contract route by
route, and the pages say what was checked and what was not.
