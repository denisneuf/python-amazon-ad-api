"""Target KPI recommendations /dsp/campaigns/targetKpi/recommendations.

Contract: Goal Seeking Bidder Target KPI Recommendation 3.0. One route, read
only despite the POST.

The two media types do not share a name: the request is
``vnd.gsbtargetkpirecommendation.v<n>`` and the answer is
``vnd.spinitialbudgetrecommendation.v<n>``. The released version is 3.4, not 1,
so that is the default here.

Only ``ClientId`` and ``Scope`` are declared: no account id header at all.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspTargetKpiRecommendations(Client):
    r"""Target KPI recommendations - /dsp/campaigns/targetKpi/recommendations

    Documentation: https://advertising.amazon.com/API/docs/en-us/target-kpi-recommendations

    Retrieves Goal Seeking Bidder (GSB) bid and budget recommendations for a KPI target.
    Uses different media types for request (``vnd.gsbtargetkpirecommendation``)
    and response (``vnd.spinitialbudgetrecommendation``). Default version ``3.4``.
    Requires ``Amazon-Advertising-API-ClientId`` and ``Amazon-Advertising-API-Scope``.
    **No account ID header**. Returns **200** with recommendation.
    """

    @sp_endpoint('/dsp/campaigns/targetKpi/recommendations', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def get_target_kpi_recommendations(self, version: str = "3.4", **kwargs) -> ApiResponse:
        r"""
        Reads the bid and budget Amazon recommends for a KPI target.

        The answer arrives as ``vnd.spinitialbudgetrecommendation``, a different name
        from the request. That one is the contract.

        Operation ID: ``GetTargetKpiRecommendations``

        Request Body (application/vnd.gsbtargetkpirecommendation.v{version}+json, required)
            Target KPI configuration for bid/budget recommendation.

            - **campaignId** (str, required): Campaign identifier.
            - **targetKpi** (object, required): Target KPI configuration.

              - **kpiType** (str, required): KPI type. Enum: ``CPA`` (Cost per acquisition), ``ROAS`` (Return on ad spend).
              - **targetValue** (float, required): Target KPI value.

            - **budget** (object, optional): Budget constraints.

              - **amount** (float): Budget amount.
              - **currency** (str): Currency code.
              - **type** (str): Budget type - ``LIFETIME`` or ``DAILY``.

            - **bidConstraints** (object, optional): Bid constraints.

              - **minBid** (float): Minimum bid.
              - **maxBid** (float): Maximum bid.
              - **currency** (str): Currency code.

        Query Parameters
            None.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Content-Type: application/vnd.gsbtargetkpirecommendation.v{version}+json (set automatically)
            Accept: application/vnd.spinitialbudgetrecommendation.v{version}+json (set automatically)

        Keyword Args

            - **version** (str): Media type version (default: "3.4"). [optional]
            - **selector** (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse: ``200`` with TargetKpiRecommendationResponse (response media type:
            ``application/vnd.spinitialbudgetrecommendation.v{version}+json``).

            - **campaignId** (str): Campaign identifier.
            - **recommendedBid** (object): Recommended bid.

              - **amount** (float): Bid amount.
              - **currency** (str): Currency code.

            - **recommendedBudget** (object): Recommended budget.

              - **amount** (float): Budget amount.
              - **currency** (str): Currency code.
              - **type** (str): Budget type - ``LIFETIME`` or ``DAILY``.

            - **estimatedKpi** (object): Estimated KPI performance.

              - **kpiType** (str): KPI type.
              - **estimatedValue** (float): Estimated KPI value.

            - **confidenceLevel** (str): Confidence level (e.g., ``HIGH``, ``MEDIUM``, ``LOW``).

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.gsbtargetkpirecommendation.v' + version + '+json'
        accept = 'application/vnd.spinitialbudgetrecommendation.v' + version + '+json'
        headers = {'Accept': accept, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)