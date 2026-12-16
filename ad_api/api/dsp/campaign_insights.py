"""Performance+ campaign insights /dsp/v1/campaign/insights.

Contract: D16GDspApiCampaignInsightsV1 3.0, the *Performance+ insights (beta)*
entry at the first level of *Amazon DSP*. One route, ``POST``, and it does not
create anything: it reads the campaign and ad group performance insights for the
ids given. Amazon uses ``POST`` because the request body carries a list.

Media type ``application/vnd.dspDspCampaignInsights.v1+json`` for the body and
for the answer, and the success status is **207**, not 200.

Headers: the contract marks ``Amazon-Advertising-API-ClientId``,
``Amazon-Advertising-API-Scope`` and ``Amazon-Advertising-AccountId`` as
required, and its operation page names ``Amazon-Advertising-AccountId`` as the
identity parameter. The client knows that header as ``Amazon-Ads-AccountId``, so
that is the one declared; a caller picks between it and the scope with
``selector``.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspCampaignInsights(Client):
    r"""Performance+ insights - /dsp/v1/campaign/insights

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-campaign-insights

    Retrieves Performance+ campaign and ad group insights (beta). Uses
    ``application/vnd.dspDspCampaignInsights.v{version}+json`` media type.
    Requires ``Amazon-Advertising-API-ClientId``, ``Amazon-Advertising-API-Scope``
    and ``Amazon-Ads-AccountId``. ``selector`` chooses ``profile_id`` | ``account_id``.
    Returns **207** multi-status (each request succeeds/fails independently).
    """

    @sp_endpoint('/dsp/v1/campaign/insights', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def get_campaign_insights(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the campaign and ad group performance insights for the ids given.
        Read only, despite the ``POST``.

        Request Body [Required]
            Media type: ``application/vnd.dspDspCampaignInsights.v{version}+json``
            | **requests** (list[object]): One to 25 insight requests. [required]
            |   Each object:
            |   | **campaignId** (str): Campaign identifier. [required]
            |   | **insightType** (str): Insight type. Enum: [required]
            |     | ``PERFORMANCE_PLUS_SHOPPER_TRAIT``: Shopper trait insights.
            |     | ``PERSONA``: Persona insights.
            |     | ``TARGETING_PERFORMANCE``: Targeting performance insights.
            |   | **adGroupId** (str): Ad group identifier. [optional]
            |   | **dateRange** (object): Date range for insights. [optional]
            |     | **startDate** (str), **endDate** (str).

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]
        - ``selector`` (str): ``'profile_id'`` or ``'account_id'``; decides
          which identity header travels. [optional]

        Returns
            ApiResponse, **207** multi-status: each request can answer or fail on
            its own. Requires ``campaign_view`` permission.
            Response schema: ``CampaignInsightsResponse``.
            | **responses** (list): Array of insight results.
            |   Each: **campaignId** (str), **adGroupId** (str), **insightType** (str),
            |     **insights** (object): Insight data (structure varies by type),
            |     **status** (str): ``SUCCESS`` or ``ERROR``, **errors** (list).
            | **requestId** (str): Request identifier.
        """
        media_type = ('application/vnd.dspDspCampaignInsights.v'
                      + version + '+json')
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)