"""Guidance /dsp/v1/guidance.

Contract: DSP Guidance 3.0, the *Guidance* entry at the first level of
*Amazon DSP*. Three read routes, one per scope: ad groups, advertisers and
campaigns.

Each route has its own request media type naming the scope, and all three share
one response type. The version appears twice in the name, as V1 and as .v1.0,
and both come from the one ``version`` argument.

Headers: Amazon-Advertising-API-ClientId and Amazon-Ads-AccountId are required,
and Amazon-Advertising-API-Scope and Accept-Language are optional. The language
goes through accept_language=.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspGuidance(Client):
    r"""Guidance - /dsp/v1/guidance

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-guidance

    Provides optimization guidance/recommendations for ad groups, advertisers,
    and campaigns. Each scope has its own request media type; all share one
    response type. Version appears twice: ``V{major}`` and ``.v{version}``.
    Requires ``ClientId`` and ``AccountId``; ``Scope`` and ``Accept-Language``
    optional via ``accept_language``. ``selector`` chooses ``profile_id`` | ``account_id``.
    Reads: **200**.

    .. deprecated:: 3.0
       All endpoints in this family are deprecated by Amazon. Use ``POST /adsApi/v1/query/recommendations`` instead.
    """

    @sp_endpoint("/dsp/v1/guidance/adGroups/list", method="POST",
                 headers=["Amazon-Advertising-API-Scope",
                          "Amazon-Ads-AccountId"])
    @Utils.deprecated
    def list_ad_group_guidance(self, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Lists the guidance for ad groups. Read only, POST because the filter goes
        in the body.

        .. deprecated:: 3.0
           This endpoint is deprecated by Amazon. Use ``POST /adsApi/v1/query/recommendations`` instead.

        **version** (str): The version, ``1.0``. Appears as ``V1`` and ``.v1.0`` in media type [optional]

        **accept_language** (str): The ``Accept-Language`` header [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspRecommendationsListAdGroupGuidanceV{major}Request.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.adGroupIdFilter**
                 - object
                 - No
                 - Filter by ad group IDs.
               * - **filters.adGroupIdFilter.adGroupIds**
                 - list[str]
                 - No
                 - Array of ad group IDs.
               * - **filters.campaignIdFilter**
                 - object
                 - No
                 - Filter by campaign IDs.
               * - **filters.campaignIdFilter.campaignIds**
                 - list[str]
                 - No
                 - Array of campaign IDs.
               * - **filters.advertiserIdFilter**
                 - object
                 - No
                 - Filter by advertiser IDs.
               * - **filters.advertiserIdFilter.advertiserIds**
                 - list[str]
                 - No
                 - Array of advertiser IDs.
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.pageSize**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Returns

        ApiResponse: ``200``.

        Response schema: ``AdGroupGuidanceListResponse`` (media type:
        ``application/vnd.dspRecommendationsListGuidanceV{major}Response.v{version}+json``).

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **guidance**
             - list
             - Array of guidance objects.
           * - **guidance[].adGroupId**
             - str
             - Ad group identifier.
           * - **guidance[].recommendationType**
             - str
             - Recommendation type.
           * - **guidance[].title**
             - str
             - Recommendation title.
           * - **guidance[].description**
             - str
             - Recommendation description.
           * - **guidance[].priority**
             - str
             - Priority level.
           * - **guidance[].estimatedImpact**
             - object
             - Estimated impact object.
           * - **guidance[].actionRequired**
             - bool
             - Whether action is required.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = ("application/vnd.dspRecommendationsListAdGroupGuidanceV"
                      + version.split(".")[0] + "Request.v" + version + "+json")
        accept = ("application/vnd.dspRecommendationsListGuidanceV"
                  + version.split(".")[0] + "Response.v" + version + "+json")
        headers = {"Accept": accept, "Content-Type": media_type}
        language = kwargs.pop("accept_language", None)
        if language:
            headers["Accept-Language"] = language
        body = Utils.convert_body(kwargs.pop("body"), False)
        return self._request(fill_query_params(kwargs.pop("path")),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint("/dsp/v1/guidance/advertisers/list", method="POST",
                 headers=["Amazon-Advertising-API-Scope",
                          "Amazon-Ads-AccountId"])
    @Utils.deprecated
    def list_advertiser_guidance(self, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Lists the guidance for advertisers. Read only.

        .. deprecated:: 3.0
           This endpoint is deprecated by Amazon. Use ``POST /adsApi/v1/query/recommendations`` instead.

        **version** (str): The version, ``1.0``. Appears as ``V1`` and ``.v1.0`` in media type [optional]

        **accept_language** (str): The ``Accept-Language`` header [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspRecommendationsListAdvertiserGuidanceV{major}Request.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.advertiserIdFilter**
                 - object
                 - **Yes**
                 - Filter by advertiser IDs.
               * - **filters.advertiserIdFilter.advertiserIds**
                 - list[str]
                 - **Yes**
                 - Array of advertiser IDs.
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.pageSize**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Returns

        ApiResponse: ``200``.

        Response schema: ``AdvertiserGuidanceListResponse`` (media type:
        ``application/vnd.dspRecommendationsListGuidanceV{major}Response.v{version}+json``).

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **guidance**
             - list
             - Array of guidance objects.
           * - **guidance[].advertiserId**
             - str
             - Advertiser identifier.
           * - **guidance[].recommendationType**
             - str
             - Recommendation type.
           * - **guidance[].title**
             - str
             - Recommendation title.
           * - **guidance[].description**
             - str
             - Recommendation description.
           * - **guidance[].priority**
             - str
             - Priority level.
           * - **guidance[].estimatedImpact**
             - object
             - Estimated impact object.
           * - **guidance[].actionRequired**
             - bool
             - Whether action is required.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = ("application/vnd.dspRecommendationsListAdvertiserGuidanceV"
                      + version.split(".")[0] + "Request.v" + version + "+json")
        accept = ("application/vnd.dspRecommendationsListGuidanceV"
                  + version.split(".")[0] + "Response.v" + version + "+json")
        headers = {"Accept": accept, "Content-Type": media_type}
        language = kwargs.pop("accept_language", None)
        if language:
            headers["Accept-Language"] = language
        body = Utils.convert_body(kwargs.pop("body"), False)
        return self._request(fill_query_params(kwargs.pop("path")),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint("/dsp/v1/guidance/campaigns/list", method="POST",
                 headers=["Amazon-Advertising-API-Scope",
                          "Amazon-Ads-AccountId"])
    @Utils.deprecated
    def list_campaign_guidance(self, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Lists the guidance for campaigns. Read only.

        .. deprecated:: 3.0
           This endpoint is deprecated by Amazon. Use ``POST /adsApi/v1/query/recommendations`` instead.

        **version** (str): The version, ``1.0``. Appears as ``V1`` and ``.v1.0`` in media type [optional]

        **accept_language** (str): The ``Accept-Language`` header [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspRecommendationsListCampaignGuidanceV{major}Request.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.campaignIdFilter**
                 - object
                 - **Yes**
                 - Filter by campaign IDs.
               * - **filters.campaignIdFilter.campaignIds**
                 - list[str]
                 - **Yes**
                 - Array of campaign IDs.
               * - **filters.advertiserIdFilter**
                 - object
                 - No
                 - Filter by advertiser IDs.
               * - **filters.advertiserIdFilter.advertiserIds**
                 - list[str]
                 - No
                 - Array of advertiser IDs.
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.pageSize**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Returns

        ApiResponse: ``200``.

        Response schema: ``CampaignGuidanceListResponse`` (media type:
        ``application/vnd.dspRecommendationsListGuidanceV{major}Response.v{version}+json``).

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **guidance**
             - list
             - Array of guidance objects.
           * - **guidance[].campaignId**
             - str
             - Campaign identifier.
           * - **guidance[].recommendationType**
             - str
             - Recommendation type.
           * - **guidance[].title**
             - str
             - Recommendation title.
           * - **guidance[].description**
             - str
             - Recommendation description.
           * - **guidance[].priority**
             - str
             - Priority level.
           * - **guidance[].estimatedImpact**
             - object
             - Estimated impact object.
           * - **guidance[].actionRequired**
             - bool
             - Whether action is required.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = ("application/vnd.dspRecommendationsListCampaignGuidanceV"
                      + version.split(".")[0] + "Request.v" + version + "+json")
        accept = ("application/vnd.dspRecommendationsListGuidanceV"
                  + version.split(".")[0] + "Response.v" + version + "+json")
        headers = {"Accept": accept, "Content-Type": media_type}
        language = kwargs.pop("accept_language", None)
        if language:
            headers["Accept-Language"] = language
        body = Utils.convert_body(kwargs.pop("body"), False)
        return self._request(fill_query_params(kwargs.pop("path")),
                             data=body, params=kwargs, headers=headers)