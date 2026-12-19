"""Discovery - Third-party Target Segments /dsp/v1/thirdPartyTargetSegments/list.

Contract: Discovery - Third-party Target Segments - V1 3.0. One read route,
plain ``application/json``.

``Amazon-Advertising-API-ClientId``, ``Scope``, and ``Amazon-Ads-AccountId``
are all required.

Success code: **200**.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryThirdPartyTargetSegments(Client):
    r"""Discovery - Third-party Target Segments - /dsp/v1/thirdPartyTargetSegments

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-thirdparty-target-segments

    Discovers third-party target segments for DSP campaigns. Single POST route
    with plain ``application/json``. All three headers required: ``ClientId``,
    ``Scope``, and ``AccountId``. ``selector`` chooses ``profile_id`` | ``account_id``.
    Reads: **200**.
    """

    @sp_endpoint('/dsp/v1/thirdPartyTargetSegments/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_third_party_target_segments(self, **kwargs) -> ApiResponse:
        r"""
        Lists the third-party target segments a campaign can target. Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **maxResults**
                 - int
                 - No
                 - Page size.
               * - **nextToken**
                 - str
                 - No
                 - Pagination token from previous response.
               * - **searchTerm**
                 - str
                 - No
                 - Search term for segment name.
               * - **dataProviderIdFilter**
                 - str
                 - No
                 - Filter by data provider ID.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Advertiser account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200`` with ThirdPartyTargetSegmentsListResponse.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **segments**
             - list
             - Array of segment objects.
           * - **segments[].segmentId**
             - str
             - Segment identifier.
           * - **segments[].name**
             - str
             - Segment name.
           * - **segments[].dataProviderId**
             - str
             - Data provider identifier.
           * - **segments[].dataProviderName**
             - str
             - Data provider name.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)