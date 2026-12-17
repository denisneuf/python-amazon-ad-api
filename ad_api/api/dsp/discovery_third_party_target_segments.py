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

        Operation ID: ``listThirdPartyTargetSegmentsV1``

        Request Body (application/json, optional)
            Filter object for pagination and search.

            - **maxResults** (int): Page size. [optional]
            - **nextToken** (str): Pagination token from previous response. [optional]
            - **searchTerm** (str): Search term for segment name. [optional]
            - **dataProviderIdFilter** (str): Filter by data provider ID. [optional]

        Query Parameters
            None.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): Advertiser account identifier.
            Content-Type: application/json (set automatically)
            Accept: application/json (set automatically)

        Returns
            ApiResponse: ``200`` with ThirdPartyTargetSegmentsListResponse.

            - **segments** (list): Array of segment objects.

              Each segment object:

              - **segmentId** (str): Segment identifier.
              - **name** (str): Segment name.
              - **dataProviderId** (str): Data provider identifier.
              - **dataProviderName** (str): Data provider name.

            - **nextToken** (str): Pagination token for next page.
            - **totalResults** (int): Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
