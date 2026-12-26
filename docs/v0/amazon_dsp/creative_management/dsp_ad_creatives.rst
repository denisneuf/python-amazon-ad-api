DSP ad creative (native)
========================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-ad-creative
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPAdCreativeAPI-V1_prod_3p.json

The native DSP ad creatives and ad experiences: create, list, update,
preview, validate, and read with their moderation status.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    dsp_ad_creatives/create_ad_creative
    dsp_ad_creatives/list_ad_creatives
    dsp_ad_creatives/update_ad_creative
    dsp_ad_creatives/list_ad_creative_moderation
    dsp_ad_creatives/list_component_moderation
    dsp_ad_creatives/preview_ad_creative
    dsp_ad_creatives/validate_ad_creative
    dsp_ad_creatives/update_ad_experiences
    dsp_ad_creatives/list_ad_experiences

.. autoclass:: ad_api.api.dsp.DspAdCreatives
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/adCreatives``
         - ``create_ad_creative``
         - ``200``
       * - ``POST /dsp/v1/adCreatives/list``
         - ``list_ad_creatives``
         - ``200``
       * - ``PATCH /dsp/v1/adCreatives/{adCreativeId}``
         - ``update_ad_creative``
         - ``204``
       * - ``POST /dsp/v1/adCreatives/moderations/list``
         - ``list_ad_creative_moderation``
         - ``200``
       * - ``POST /dsp/v1/adCreatives/componentModerations/list``
         - ``list_component_moderation``
         - ``200``
       * - ``POST /dsp/v1/adCreatives/preview``
         - ``preview_ad_creative``
         - ``200``
       * - ``GET /dsp/v1/adCreatives/{adCreativeId}/validation``
         - ``validate_ad_creative``
         - ``200``
       * - ``PUT /dsp/v1/adExperiences``
         - ``update_ad_experiences``
         - ``204``
       * - ``POST /dsp/v1/adExperiences/list``
         - ``list_ad_experiences``
         - ``200``

    ### Two creative APIs, two products

    This is the native Amazon DSP creative API. It replaces the old
    ``/dsp/creatives/*`` endpoints, deprecated by Amazon, and it only
    supports DSP line items.

    Sponsored Display creatives are a different product and a different
    API: see :doc:`creatives`, whose paths start with ``/sd/creatives``.
    They are not migrated to this API.

    ### Notes

    Each endpoint uses its own vendor media type, set automatically.

    Both ``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-AccountId``
    are declared; ``Amazon-Advertising-API-ClientId`` is added
    automatically by the base client.

    ### Example

    .. code-block:: python

        from ad_api.api.dsp import DspAdCreatives

        client = DspAdCreatives(account='my_account', debug=False)

        res = client.list_ad_creatives(body={'maxResults': 50})
