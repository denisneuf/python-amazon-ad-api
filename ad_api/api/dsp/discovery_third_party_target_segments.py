"""Discovery - Third-party Target Segments /dsp/v1/thirdPartyTargetSegments/list.

Contract: Discovery - Third-party Target Segments - V1 3.0. One read route,
plain ``application/json``.

All three headers are required here, ``Scope`` included.

"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryThirdPartyTargetSegments(Client):
    r"""Discovery - Third-party Target Segments - /dsp/v1/thirdPartyTargetSegments

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-thirdparty-target-segments
    """

    @sp_endpoint('/dsp/v1/thirdPartyTargetSegments/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_third_party_target_segments(self, **kwargs) -> ApiResponse:
        r"""
        Lists the third-party target segments a campaign can target. Read only.

        Request Body [Optional]
            Plain ``application/json`` filter object.
            | **maxResults** (int): Page size. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]
            | **searchTerm** (str): Search term for segment name. [optional]
            | **dataProviderIdFilter** (str): Filter by data provider ID. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the segments.
            Response schema: ``ThirdPartyTargetSegmentsListResponse``.
            | **segments** (list): Array of segment objects.
            |   Each: **segmentId** (str), **name** (str), **dataProviderId** (str), **dataProviderName** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
