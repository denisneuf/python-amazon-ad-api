Sponsored TV
============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-tv-open-beta
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/SponsoredTV_prod_3p.json

Campaign management beta: nine resources over 26 routes, all under ``/st/``.

.. list-table::
    :header-rows: 1
    :widths: 62 38

    * - Page
      - Module
    * - :doc:`Ad Groups <st/ad_groups>`
      - ``ad_api.api.st.AdGroups``
    * - :doc:`Ads <st/ads>`
      - ``ad_api.api.st.Ads``
    * - :doc:`Campaigns <st/campaigns>`
      - ``ad_api.api.st.Campaigns``
    * - :doc:`Creatives <st/creatives>`
      - ``ad_api.api.st.Creatives``
    * - :doc:`Creatives Moderations <st/creatives_moderations>`
      - ``ad_api.api.st.CreativesModerations``
    * - :doc:`Creatives Preview <st/creatives_preview>`
      - ``ad_api.api.st.CreativesPreview``
    * - :doc:`Forecasts <st/forecasts>`
      - ``ad_api.api.st.Forecasts``
    * - :doc:`Locations <st/locations>`
      - ``ad_api.api.st.Locations``
    * - :doc:`Targets <st/targets>`
      - ``ad_api.api.st.Targets``

.. toctree::
    :maxdepth: 1
    :hidden:

    st/ad_groups
    st/ads
    st/campaigns
    st/creatives
    st/creatives_moderations
    st/creatives_preview
    st/forecasts
    st/locations
    st/targets
