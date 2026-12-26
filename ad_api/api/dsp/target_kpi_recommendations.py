"""Target KPI recommendations /dsp/campaigns/targetKpi/recommendations.

Contract: Goal Seeking Bidder Target KPI Recommendation 3.0. One route, read
only despite the POST.

The two media types do not share a name: the request is
``vnd.gsbtargetkpirecommendation.v<n>`` and the answer is
``vnd.spinitialbudgetrecommendation.v<n>``. The released version is 3.4, not 1,
so that is the default here.

Required headers: ``Amazon-Advertising-API-Scope``
Optional: ``Amazon-Advertising-API-ClientId`` (added by client)
No account ID header.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspTargetKpiRecommendations(Client):
    r"""Target KPI recommendations - /dsp/campaigns/targetKpi/recommendations

    Documentation: https://advertising.amazon.com/API/docs/en-us/target-kpi-recommendations

    Retrieves Goal Seeking Bidder (GSB) bid and budget recommendations for a KPI target.
    Uses different media types for request (``vnd.gsbtargetkpirecommendation.v{version}+json``)
    and response (``vnd.spinitialbudgetrecommendation.v{version}+json``). Default version ``3.4``.
    Requires ``Amazon-Advertising-API-Scope`` header. **No account ID header**.
    ``Amazon-Advertising-API-ClientId`` is sent by client automatically.
    Returns **200** with recommendation.
    """

    @sp_endpoint('/dsp/campaigns/targetKpi/recommendations', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def get_target_kpi_recommendations(self, version: str = "3.4", **kwargs) -> ApiResponse:
        r"""
        Reads the bid and budget Amazon recommends for a KPI target.

        The answer arrives as ``vnd.spinitialbudgetrecommendation``, a different name
        from the request. That one is the contract.

        Keyword Args
            - **version** (str): Media type version (default: "3.4") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Target KPI configuration for bid/budget recommendation (required)

              - **campaignId** (str): Campaign identifier. [required]
              - **targetKpi** (dict): Target KPI configuration. [required]
                - **kpiType** (str): KPI type. Enum: ``CPA`` (Cost per acquisition), ``ROAS`` (Return on ad spend).
                - **targetValue** (float): Target KPI value.
              - **budget** (dict): Budget constraints. [optional]
                - **amount** (float): Budget amount.
                - **currency** (str): Currency code.
                - **type** (str): Budget type - ``LIFETIME`` or ``DAILY``.
              - **bidConstraints** (dict): Bid constraints. [optional]
                - **minBid** (float): Minimum bid.
                - **maxBid** (float): Maximum bid.
                - **currency** (str): Currency code.

        Returns
            ApiResponse: ``200`` with TargetKpiRecommendationResponse
            (response media type: ``application/vnd.spinitialbudgetrecommendation.v{version}+json``).

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **campaignId**
                 - str
                 - Campaign identifier.
               * - **recommendedBid**
                 - object
                 - Recommended bid.
               * - **recommendedBudget**
                 - object
                 - Recommended budget.
               * - **estimatedKpi**
                 - object
                 - Estimated KPI performance.
               * - **confidenceLevel**
                 - str
                 - Confidence level (e.g., ``HIGH``, ``MEDIUM``, ``LOW``).

            **recommendedBid** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **amount**
                 - float
                 - Bid amount.
               * - **currency**
                 - str
                 - Currency code.

            **recommendedBudget** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **amount**
                 - float
                 - Budget amount.
               * - **currency**
                 - str
                 - Currency code.
               * - **type**
                 - str
                 - Budget type - ``LIFETIME`` or ``DAILY``.

            **estimatedKpi** object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **kpiType**
                 - str
                 - KPI type.
               * - **estimatedValue**
                 - float
                 - Estimated KPI value.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.gsbtargetkpirecommendation.v' + version + '+json'
        accept = 'application/vnd.spinitialbudgetrecommendation.v' + version + '+json'
        headers = {'Accept': accept, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
