.. _dsp-combined-audiences:

.. rst-class:: hide-me

Combined audiences
==================

.. rubric:: Combined Audience API
   :class: fake-h1

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-combined-audiences
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/CombinedAudienceAPI_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/CombinedAudienceAPI_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.dsp.combined_audiences.DspCombinedAudiences``

.. autoclass:: ad_api.api.dsp.combined_audiences.DspCombinedAudiences
   :noindex:
   :no-members:

.. _dsp-combined-audiences-create-combined-audience:

create_combined_audience
-------------------------

POST /dsp/audiences/combinedAudiences -- CreateCombinedAudience

Creates a combined audience from the ones it is built on.

.. automethod:: ad_api.api.dsp.combined_audiences.DspCombinedAudiences.create_combined_audience
   :noindex:

.. _dsp-combined-audiences-get-combined-audience:

get_combined_audience
---------------------

GET /dsp/audiences/combinedAudiences/{audienceId} -- GetCombinedAudienceDetails

Reads one combined audience.

.. automethod:: ad_api.api.dsp.combined_audiences.DspCombinedAudiences.get_combined_audience
   :noindex: