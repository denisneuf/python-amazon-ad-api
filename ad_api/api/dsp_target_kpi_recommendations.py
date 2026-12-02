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
    """

    @sp_endpoint('/dsp/campaigns/targetKpi/recommendations', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def get_target_kpi_recommendations(self, version: str = "3.4", **kwargs) -> ApiResponse:
        r"""
        Reads the bid and budget Amazon recommends for a KPI target.

        The answer arrives as ``vnd.spinitialbudgetrecommendation``, a different name
        from the request. That one is the contract.

        Keyword Args

        - ``version`` (str): the version in the media type, ``3.4``. [optional]

        Returns
            ApiResponse, ``200``, with the recommendation.
        """
        media_type = 'application/vnd.gsbtargetkpirecommendation.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
