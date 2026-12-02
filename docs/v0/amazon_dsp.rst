Amazon DSP
==========

Campaign management, Creative management, Deal management, Measurement, Audiences
and Seats, in the vendor's order. The families inside Audiences are listed on
its own page.

.. list-table::
    :header-rows: 1
    :widths: 46 14

    * - Page
      - In this library
    * - :doc:`Campaign management <amazon_dsp/campaign_management>`
      - yes
    * - :doc:`Creative management <amazon_dsp/creative_management>`
      - yes
    * - :doc:`Deal management <amazon_dsp/deal_management>`
      - yes
    * - :doc:`Measurement (beta) <../api/dsp_measurement>`
      - yes
    * - :doc:`Audiences <amazon_dsp/audiences>`
      - yes
    * - :doc:`Seats <amazon_dsp/seats>`
      - yes

.. toctree::
    :maxdepth: 1
    :hidden:

    Campaign management <amazon_dsp/campaign_management>
    Creative management <amazon_dsp/creative_management>
    Deal management <amazon_dsp/deal_management>
    Measurement (beta) <../api/dsp_measurement>
    Audiences <amazon_dsp/audiences>
    Seats <amazon_dsp/seats>

No DSP family can be tested here: the account has no DSP entity, so every route
answers as if the caller had no access. The code follows each contract route by
route, and the pages say what was checked and what was not.
