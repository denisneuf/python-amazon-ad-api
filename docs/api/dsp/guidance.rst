Guidance
========


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-guidance
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPGuidance_prod_3p.json

What Amazon recommends changing on an ad group, an advertiser or a campaign.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    dsp_guidance/list_ad_group_guidance
    dsp_guidance/list_advertiser_guidance
    dsp_guidance/list_campaign_guidance


.. list-table::
    :header-rows: 1
    :widths: 10 30 30 30

    * - Method
      - Endpoint
      - Parameters
      - Python
    * - POST
      - ``/dsp/v1/guidance/adGroups/list``
      - body
      - :meth:`ad_api.api.dsp.DspGuidance.list_ad_group_guidance`
    * - POST
      - ``/dsp/v1/guidance/advertisers/list``
      - body
      - :meth:`ad_api.api.dsp.DspGuidance.list_advertiser_guidance`
    * - POST
      - ``/dsp/v1/guidance/campaigns/list``
      - body
      - :meth:`ad_api.api.dsp.DspGuidance.list_campaign_guidance`

.. autoclass:: ad_api.api.dsp.DspGuidance
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/guidance/adGroups/list``
         - ``list_ad_group_guidance``
         - ``200``
       * - ``POST /dsp/v1/guidance/advertisers/list``
         - ``list_advertiser_guidance``
         - ``200``
       * - ``POST /dsp/v1/guidance/campaigns/list``
         - ``list_campaign_guidance``
         - ``200``

    ### The media types have their own shape

    The media type is not the simple ``.v<n>+json`` of the rest of DSP: the
    name carries the version twice, as ``V1`` and as ``.v1.0``. Each route names its scope in
    the request type; all three share one response type:

    | Ad groups | ``vnd.dspRecommendationsListAdGroupGuidanceV1Request.v1.0`` |
    | Advertisers | ``vnd.dspRecommendationsListAdvertiserGuidanceV1Request.v1.0`` |
    | Campaigns | ``vnd.dspRecommendationsListCampaignGuidanceV1Request.v1.0`` |
    | Answer | ``vnd.dspRecommendationsListGuidanceV1Response.v1.0`` |

    Each method takes ``version`` (default ``1.0``) and uses it for both halves:
    ``version="2.0"`` gives ``...GuidanceV2Request.v2.0+json``.

    ### The headers

    ``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId`` are
    **required**; ``Amazon-Advertising-API-Scope`` and ``Accept-Language`` are
    optional. The language goes through ``accept_language=``, which the methods
    put in the header themselves.

    Errors answer ``vnd.dsprecommendationserror.v1.0+json``, not the same type
    as the body.

    ### Example

    .. code-block:: python

        from ad_api.api import DspGuidance

        client = DspGuidance(account='my_account', debug=False)

        res = client.list_campaign_guidance(
            body={...}, accept_language='es-ES')