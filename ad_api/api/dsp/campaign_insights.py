"""Performance+ campaign insights /dsp/v1/campaign/insights.

Contract: D16GDspApiCampaignInsightsV1 3.0, the *Performance+ insights (beta)*
entry at the first level of *Amazon DSP*. One route, ``POST``, and it does not
create anything: it reads the campaign and ad group performance insights for the
ids given. Amazon uses ``POST`` because the request body carries a list.

Media type ``application/vnd.dspDspCampaignInsights.v1+json`` for the body and
for the answer, and the success status is **207**, not 200.

Required headers: ``Amazon-Advertising-API-Scope``, ``Amazon-Ads-AccountId``
Optional: ``Amazon-Advertising-API-ClientId`` (added by client)
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspCampaignInsights(Client):
    r"""Performance+ insights - /dsp/v1/campaign/insights

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-campaign-insights

    Retrieves Performance+ campaign and ad group insights (beta). Uses
    ``application/vnd.dspDspCampaignInsights.v{version}+json`` media type.
    Requires ``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-AccountId`` headers.
    ``Amazon-Advertising-API-ClientId`` is sent by client automatically.
    ``selector`` chooses ``profile_id`` | ``account_id``.
    Returns **207** multi-status (each request succeeds/fails independently).
    """

    @sp_endpoint('/dsp/v1/campaign/insights', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def get_campaign_insights(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the campaign and ad group performance insights for the ids given.
        Read only, despite the ``POST``.

        Keyword Args
            - **version** (str): Media type version (default: "1") [optional]
            - **body** (list[dict]): Array of insight requests, 1-25 items (required)

              Each request object (DspCampaignInsightRequest):

              - **campaignId** (str): Campaign identifier. [required]
              - **insightType** (str): Insight type. Enum: [required]
                ``PERFORMANCE_PLUS_SHOPPER_TRAIT``: Shopper trait insights.
                ``PERSONA``: Persona insights.
                ``TARGETING_PERFORMANCE``: Targeting performance insights.
              - **adGroupId** (str): Ad group identifier. [optional]
              - **dateRange** (dict): Date range for insights. [optional]
                - **startDate** (str): Start date (ISO 8601).
                - **endDate** (str): End date (ISO 8601).

        Returns
            ApiResponse: **207** multi-status; each request succeeds/fails independently.
            Requires ``campaign_view`` permission.
            Response schema: ``CampaignInsightsResponse`` (application/vnd.dspDspCampaignInsights.v{version}+json).

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **responses**
                 - list[object]
                 - Array of insight results.
               * - **requestId**
                 - str
                 - Request identifier.

            Each response object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **campaignId**
                 - str
                 - Campaign identifier.
               * - **adGroupId**
                 - str
                 - Ad group identifier.
               * - **insightType**
                 - str
                 - Insight type.
               * - **insights**
                 - object
                 - Insight data (structure varies by type).
               * - **status**
                 - str
                 - ``SUCCESS`` or ``ERROR``.
               * - **errors**
                 - list
                 - Error details if status is ERROR.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = ('application/vnd.dspDspCampaignInsights.v'
                      + version + '+json')
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
