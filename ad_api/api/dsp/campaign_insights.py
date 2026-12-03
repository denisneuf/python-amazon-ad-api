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
    """

    @sp_endpoint('/dsp/v1/campaign/insights', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def get_campaign_insights(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the campaign and ad group performance insights for the ids given.
        Read only, despite the ``POST``.

        Request Body [Required]
            | **requests** (list): one to twenty-five entries. Each one takes
            |   ``campaignId`` (required), ``insightType`` (required) and,
            |   optionally, ``adGroupId``.

        ``insightType`` is ``PERFORMANCE_PLUS_SHOPPER_TRAIT``, ``PERSONA`` or
        ``TARGETING_PERFORMANCE``.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]
        - ``selector`` (str): ``'profile_id'`` or ``'account_id'``; decides
          which identity header travels. [optional]

        Returns
            ApiResponse, **207** multi-status: each request can answer or fail on
            its own. Requires ``campaign_view``.
        """
        media_type = ('application/vnd.dspDspCampaignInsights.v'
                      + version + '+json')
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
