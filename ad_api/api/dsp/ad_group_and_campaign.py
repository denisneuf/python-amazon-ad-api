"""Ad Group and Campaign /dsp/v1.

Contract: Ad Group and Campaign - V1 3.0, the first child of *Campaign
management* in the vendor tree. Six operations over four paths: the two PATCH
share their path with the two POST, which is why the tree counts four.

Plain ``application/json`` throughout: no ``vnd`` type and no version to build.

Headers: ``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId`` are
required, ``Amazon-Advertising-API-Scope`` is optional and ``selector`` decides
between the last two.

**207 is the normal answer** on the four writes, one result per entity. The two
``list`` routes answer 200, because a read either succeeds or does not.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspAdGroupAndCampaign(Client):
    r"""Ad Group and Campaign - /dsp/v1

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-ad-group-and-campaign

    Manages campaigns and ad groups in bulk operations. Uses plain ``application/json``
    (no vendor media type). Requires ``Amazon-Advertising-API-ClientId`` and
    ``Amazon-Ads-AccountId``; ``Amazon-Advertising-API-Scope`` optional.
    ``selector`` (``profile_id`` | ``account_id``) chooses the scoping.
    Writes return **207** multi-status; reads return **200**.
    """

    @sp_endpoint('/dsp/v1/campaigns', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Creates campaigns in bulk. The body carries a list, which is why the answer is 207:
        one result per campaign, and one failure does not sink the rest.

        OperationId: CreateCampaignsV1

        Request Body [Required]
            application/json

            CampaignsCreateRequest:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - campaigns
                 - array[CampaignCreate]
                 - **Yes**
                 - Array of campaign objects to create. Min 1, max 100.

            CampaignCreate:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - name
                 - string
                 - **Yes**
                 - Campaign name. Max 255 characters.
               * - budget
                 - Budget
                 - **Yes**
                 - Budget configuration.
               * - startDate
                 - string
                 - **Yes**
                 - ISO 8601 start date.
               * - endDate
                 - string
                 - No
                 - ISO 8601 end date.
               * - state
                 - string
                 - **Yes**
                 - Campaign state. Enum: ENABLED, PAUSED, ARCHIVED.
               * - targeting
                 - object
                 - No
                 - Targeting criteria.

            Budget:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - amount
                 - number
                 - **Yes**
                 - Budget amount.
               * - currency
                 - string
                 - **Yes**
                 - Currency code (e.g., USD).
               * - type
                 - string
                 - **Yes**
                 - Budget type. Enum: LIFETIME, DAILY.

        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/json
               * - Content-Type
                 - Yes
                 - application/json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID
               * - Amazon-Advertising-API-ClientId
                 - Yes
                 - Client ID (sent by client automatically)

        Returns
            ApiResponse

            **207** Success - CampaignsCreateResponse:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - campaigns
                 - array[CampaignCreateResult]
                 - One result per campaign.
               * - requestId
                 - string
                 - Request identifier.

            CampaignCreateResult:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - campaignId
                 - string
                 - Campaign identifier.
               * - status
                 - string
                 - Result status. Enum: SUCCESS, ERROR.
               * - errors
                 - array[Error]
                 - Error details if status is ERROR.

        **Error Responses** (all application/json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - Error
                 - Malformed JSON
               * - 401
                 - Error
                 - Unauthenticated Request
               * - 403
                 - Error
                 - Entity not allowed
               * - 404
                 - Error
                 - Resource Not Found
               * - 415
                 - Error
                 - Invalid accept header
               * - 429
                 - Error
                 - Too Many Requests
               * - 500
                 - Error
                 - Internal Server Error

        Keyword Args
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with bulk campaign creation results.
        """
        media_type = 'application/json'
        headers = {'Accept': media_type,
                   'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Updates campaigns in bulk. Same path as the create; the verb is the difference.

        OperationId: UpdateCampaignsV1

        Request Body [Required]
            application/json

            CampaignsUpdateRequest:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - campaigns
                 - array[CampaignUpdate]
                 - **Yes**
                 - Array of campaign objects to update. Min 1, max 100.

            CampaignUpdate:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - campaignId
                 - string
                 - **Yes**
                 - Campaign identifier.
               * - name
                 - string
                 - No
                 - Campaign name. Max 255 characters.
               * - budget
                 - Budget
                 - No
                 - Budget configuration.
               * - startDate
                 - string
                 - No
                 - ISO 8601 start date.
               * - endDate
                 - string
                 - No
                 - ISO 8601 end date.
               * - state
                 - string
                 - No
                 - Campaign state. Enum: ENABLED, PAUSED, ARCHIVED.
               * - targeting
                 - object
                 - No
                 - Targeting criteria.

            Budget:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - amount
                 - number
                 - **Yes**
                 - Budget amount.
               * - currency
                 - string
                 - **Yes**
                 - Currency code (e.g., USD).
               * - type
                 - string
                 - **Yes**
                 - Budget type. Enum: LIFETIME, DAILY.

        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/json
               * - Content-Type
                 - Yes
                 - application/json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID
               * - Amazon-Advertising-API-ClientId
                 - Yes
                 - Client ID (sent by client automatically)

        Returns
            ApiResponse

            **207** Success - CampaignsUpdateResponse:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - campaigns
                 - array[CampaignUpdateResult]
                 - One result per campaign.
               * - requestId
                 - string
                 - Request identifier.

            CampaignUpdateResult:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - campaignId
                 - string
                 - Campaign identifier.
               * - status
                 - string
                 - Result status. Enum: SUCCESS, ERROR.
               * - errors
                 - array[Error]
                 - Error details if status is ERROR.

        **Error Responses** (all application/json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - Error
                 - Malformed JSON
               * - 401
                 - Error
                 - Unauthenticated Request
               * - 403
                 - Error
                 - Entity not allowed
               * - 404
                 - Error
                 - Resource Not Found
               * - 415
                 - Error
                 - Invalid accept header
               * - 429
                 - Error
                 - Too Many Requests
               * - 500
                 - Error
                 - Internal Server Error

        Keyword Args
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with bulk campaign update results.
        """
        media_type = 'application/json'
        headers = {'Accept': media_type,
                   'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Lists campaigns. Read only, POST because the filters go in the body.

        OperationId: ListCampaignsV1

        Request Body [Optional]
            application/json

            CampaignsListRequest:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - filters
                 - CampaignsListFilters
                 - No
                 - Filter criteria.
               * - sort
                 - Sort
                 - No
                 - Sort configuration.
               * - pagination
                 - Pagination
                 - No
                 - Pagination settings.

            CampaignsListFilters:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - campaignIdFilter
                 - CampaignIdFilter
                 - No
                 - Filter by campaign IDs.
               * - stateFilter
                 - StateFilter
                 - No
                 - Filter by campaign state.
               * - nameFilter
                 - NameFilter
                 - No
                 - Filter by name pattern.

            CampaignIdFilter:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - campaignIds
                 - array[string]
                 - **Yes**
                 - Array of campaign IDs. Max 100.

            StateFilter:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - states
                 - array[string]
                 - **Yes**
                 - Array of states. Enum: ENABLED, PAUSED, ARCHIVED.

            NameFilter:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - name
                 - string
                 - **Yes**
                 - Name substring to match.

            Sort:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - field
                 - string
                 - **Yes**
                 - Sort field. Enum: name, createdAt, updatedAt.
               * - order
                 - string
                 - **Yes**
                 - Sort order. Enum: ASC, DESC.

            Pagination:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - pageSize
                 - integer
                 - No
                 - Page size [1, 1000], default 100.
               * - nextToken
                 - string
                 - No
                 - Pagination token from previous response.

        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/json
               * - Content-Type
                 - Yes
                 - application/json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID
               * - Amazon-Advertising-API-ClientId
                 - Yes
                 - Client ID (sent by client automatically)

        Returns
            ApiResponse

            **200** Success - CampaignsListResponse:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - campaigns
                 - array[Campaign]
                 - Array of campaign objects.
               * - nextToken
                 - string
                 - Pagination token for next page.
               * - totalResults
                 - integer
                 - Total matching results.

            Campaign:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - campaignId
                 - string
                 - Campaign identifier.
               * - name
                 - string
                 - Campaign name.
               * - state
                 - string
                 - Campaign state. Enum: ENABLED, PAUSED, ARCHIVED.
               * - budget
                 - Budget
                 - Budget configuration.
               * - startDate
                 - string
                 - ISO 8601 start date.
               * - endDate
                 - string
                 - ISO 8601 end date.
               * - createdAt
                 - string
                 - Creation timestamp.
               * - updatedAt
                 - string
                 - Last update timestamp.

        **Error Responses** (all application/json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - Error
                 - Malformed JSON
               * - 401
                 - Error
                 - Unauthenticated Request
               * - 403
                 - Error
                 - Entity not allowed
               * - 404
                 - Error
                 - Resource Not Found
               * - 415
                 - Error
                 - Invalid accept header
               * - 429
                 - Error
                 - Too Many Requests
               * - 500
                 - Error
                 - Internal Server Error

        Keyword Args
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with campaign list and pagination.
        """
        media_type = 'application/json'
        headers = {'Accept': media_type,
                   'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adGroups', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        Creates ad groups in bulk.

        OperationId: CreateAdGroupsV1

        Request Body [Required]
            application/json

            AdGroupsCreateRequest:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - adGroups
                 - array[AdGroupCreate]
                 - **Yes**
                 - Array of ad group objects to create. Min 1, max 100.

            AdGroupCreate:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - name
                 - string
                 - **Yes**
                 - Ad group name. Max 255 characters.
               * - campaignId
                 - string
                 - **Yes**
                 - Parent campaign identifier.
               * - state
                 - string
                 - **Yes**
                 - Ad group state. Enum: ENABLED, PAUSED, ARCHIVED.
               * - bid
                 - Bid
                 - **Yes**
                 - Bid configuration.
               * - targeting
                 - object
                 - **Yes**
                 - Targeting criteria.
               * - targetingSettings.thirdPartySellerSupplierType
                 - string
                 - No
                 - Optional. Enum: DIRECT_AND_RESOLD, DIRECT_ONLY.
               * - creativeIds
                 - array[string]
                 - No
                 - Array of creative IDs.
               * - frequencyCap
                 - object
                 - No
                 - Frequency capping settings.
               * - schedule
                 - object
                 - No
                 - Flight schedule.

            Bid:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - amount
                 - number
                 - **Yes**
                 - Bid amount.
               * - currency
                 - string
                 - **Yes**
                 - Currency code.

        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/json
               * - Content-Type
                 - Yes
                 - application/json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID
               * - Amazon-Advertising-API-ClientId
                 - Yes
                 - Client ID (sent by client automatically)

        Returns
            ApiResponse

            **207** Success - AdGroupsCreateResponse:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - adGroups
                 - array[AdGroupCreateResult]
                 - One result per ad group.
               * - requestId
                 - string
                 - Request identifier.

            AdGroupCreateResult:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - adGroupId
                 - string
                 - Ad group identifier.
               * - status
                 - string
                 - Result status. Enum: SUCCESS, ERROR.
               * - errors
                 - array[Error]
                 - Error details if status is ERROR.

        **Error Responses** (all application/json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - Error
                 - Malformed JSON
               * - 401
                 - Error
                 - Unauthenticated Request
               * - 403
                 - Error
                 - Entity not allowed
               * - 404
                 - Error
                 - Resource Not Found
               * - 415
                 - Error
                 - Invalid accept header
               * - 429
                 - Error
                 - Too Many Requests
               * - 500
                 - Error
                 - Internal Server Error

        Keyword Args
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with bulk ad group creation results.
        """
        media_type = 'application/json'
        headers = {'Accept': media_type,
                   'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adGroups', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        Updates ad groups in bulk.

        OperationId: UpdateAdGroupsV1

        Request Body [Required]
            application/json

            AdGroupsUpdateRequest:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - adGroups
                 - array[AdGroupUpdate]
                 - **Yes**
                 - Array of ad group objects to update. Min 1, max 100.

            AdGroupUpdate:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - adGroupId
                 - string
                 - **Yes**
                 - Ad group identifier.
               * - name
                 - string
                 - No
                 - Ad group name. Max 255 characters.
               * - state
                 - string
                 - No
                 - Ad group state. Enum: ENABLED, PAUSED, ARCHIVED.
               * - bid
                 - Bid
                 - No
                 - Bid configuration.
               * - targeting
                 - object
                 - No
                 - Targeting criteria.
               * - targetingSettings.thirdPartySellerSupplierType
                 - string
                 - No
                 - Optional. Enum: DIRECT_AND_RESOLD, DIRECT_ONLY.
               * - creativeIds
                 - array[string]
                 - No
                 - Array of creative IDs.
               * - frequencyCap
                 - object
                 - No
                 - Frequency capping settings.
               * - schedule
                 - object
                 - No
                 - Flight schedule.

            Bid:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - amount
                 - number
                 - **Yes**
                 - Bid amount.
               * - currency
                 - string
                 - **Yes**
                 - Currency code.

        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/json
               * - Content-Type
                 - Yes
                 - application/json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID
               * - Amazon-Advertising-API-ClientId
                 - Yes
                 - Client ID (sent by client automatically)

        Returns
            ApiResponse

            **207** Success - AdGroupsUpdateResponse:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - adGroups
                 - array[AdGroupUpdateResult]
                 - One result per ad group.
               * - requestId
                 - string
                 - Request identifier.

            AdGroupUpdateResult:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - adGroupId
                 - string
                 - Ad group identifier.
               * - status
                 - string
                 - Result status. Enum: SUCCESS, ERROR.
               * - errors
                 - array[Error]
                 - Error details if status is ERROR.

        **Error Responses** (all application/json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - Error
                 - Malformed JSON
               * - 401
                 - Error
                 - Unauthenticated Request
               * - 403
                 - Error
                 - Entity not allowed
               * - 404
                 - Error
                 - Resource Not Found
               * - 415
                 - Error
                 - Invalid accept header
               * - 429
                 - Error
                 - Too Many Requests
               * - 500
                 - Error
                 - Internal Server Error

        Keyword Args
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with bulk ad group update results.
        """
        media_type = 'application/json'
        headers = {'Accept': media_type,
                   'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        Lists ad groups. Read only.

        OperationId: ListAdGroupsV1

        Request Body [Optional]
            application/json

            AdGroupsListRequest:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - filters
                 - AdGroupsListFilters
                 - No
                 - Filter criteria.
               * - sort
                 - Sort
                 - No
                 - Sort configuration.
               * - pagination
                 - Pagination
                 - No
                 - Pagination settings.

            AdGroupsListFilters:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - adGroupIdFilter
                 - AdGroupIdFilter
                 - No
                 - Filter by ad group IDs.
               * - campaignIdFilter
                 - CampaignIdFilter
                 - No
                 - Filter by parent campaign ID.
               * - stateFilter
                 - StateFilter
                 - No
                 - Filter by ad group state.
               * - nameFilter
                 - NameFilter
                 - No
                 - Filter by name pattern.

            AdGroupIdFilter:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - adGroupIds
                 - array[string]
                 - **Yes**
                 - Array of ad group IDs. Max 100.

            CampaignIdFilter:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - campaignIds
                 - array[string]
                 - **Yes**
                 - Array of campaign IDs. Max 100.

            StateFilter:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - states
                 - array[string]
                 - **Yes**
                 - Array of states. Enum: ENABLED, PAUSED, ARCHIVED.

            NameFilter:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - name
                 - string
                 - **Yes**
                 - Name substring to match.

            Sort:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - field
                 - string
                 - **Yes**
                 - Sort field. Enum: name, createdAt, updatedAt.
               * - order
                 - string
                 - **Yes**
                 - Sort order. Enum: ASC, DESC.

            Pagination:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - pageSize
                 - integer
                 - No
                 - Page size [1, 1000], default 100.
               * - nextToken
                 - string
                 - No
                 - Pagination token from previous response.

        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/json
               * - Content-Type
                 - Yes
                 - application/json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID
               * - Amazon-Advertising-API-ClientId
                 - Yes
                 - Client ID (sent by client automatically)

        Returns
            ApiResponse

            **200** Success - AdGroupsListResponse:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - adGroups
                 - array[AdGroup]
                 - Array of ad group objects.
               * - nextToken
                 - string
                 - Pagination token for next page.
               * - totalResults
                 - integer
                 - Total matching results.

            AdGroup:

            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - adGroupId
                 - string
                 - Ad group identifier.
               * - name
                 - string
                 - Ad group name.
               * - campaignId
                 - string
                 - Parent campaign identifier.
               * - state
                 - string
                 - Ad group state. Enum: ENABLED, PAUSED, ARCHIVED.
               * - bid
                 - Bid
                 - Bid configuration.
               * - targeting
                 - object
                 - Targeting criteria.
               * - targetingSettings.thirdPartySellerSupplierType
                 - string
                 - Optional. Enum: DIRECT_AND_RESOLD, DIRECT_ONLY.
               * - createdAt
                 - string
                 - Creation timestamp.
               * - updatedAt
                 - string
                 - Last update timestamp.

        **Error Responses** (all application/json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - Error
                 - Malformed JSON
               * - 401
                 - Error
                 - Unauthenticated Request
               * - 403
                 - Error
                 - Entity not allowed
               * - 404
                 - Error
                 - Resource Not Found
               * - 415
                 - Error
                 - Invalid accept header
               * - 429
                 - Error
                 - Too Many Requests
               * - 500
                 - Error
                 - Internal Server Error

        Keyword Args
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with ad group list and pagination.
        """
        media_type = 'application/json'
        headers = {'Accept': media_type,
                   'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)