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

        Request Body [Required]
            Media type: ``application/json``
            | **campaigns** (list[object]): Array of campaign objects to create. [required]
            |   Each object:
            |   | **name** (str): Campaign name. [required]
            |   | **budget** (object): Budget configuration. [required]
            |   |   **amount** (float): Budget amount. [required]
            |   |   **currency** (str): Currency code (e.g., ``USD``). [required]
            |   |   **type** (str): Budget type. Enum: ``LIFETIME``, ``DAILY``. [required]
            |   | **startDate** (str): ISO 8601 start date. [required]
            |   | **endDate** (str): ISO 8601 end date. [optional]
            |   | **state** (str): Campaign state. Enum: ``ENABLED``, ``PAUSED``, ``ARCHIVED``. [required]
            |   | **targeting** (object): Targeting criteria. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per campaign.
            Response schema: ``CampaignsCreateResponse``.
            | **campaigns** (list): Array of campaign results.
            |   Each: **campaignId** (str), **status** (str), **errors** (list).
            | **requestId** (str): Request identifier.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Updates campaigns in bulk. Same path as the create; the verb is the difference.

        Request Body [Required]
            Media type: ``application/json``
            | **campaigns** (list[object]): Array of campaign objects to update. [required]
            |   Each object:
            |   | **campaignId** (str): Campaign identifier. [required]
            |   | **name** (str): Campaign name. [optional]
            |   | **budget** (object): Budget configuration. [optional]
            |   |   **amount** (float), **currency** (str), **type** (str).
            |   | **startDate** (str): ISO 8601 start date. [optional]
            |   | **endDate** (str): ISO 8601 end date. [optional]
            |   | **state** (str): Campaign state. Enum: ``ENABLED``, ``PAUSED``, ``ARCHIVED``. [optional]
            |   | **targeting** (object): Targeting criteria. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``CampaignsUpdateResponse``.
            | **campaigns** (list): Array of campaign results.
            |   Each: **campaignId** (str), **status** (str), **errors** (list).
            | **requestId** (str): Request identifier.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Lists campaigns. Read only, `POST` because the filters go in the body.

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **campaignIdFilter** (object): Filter by campaign IDs.
            |     **campaignIds** (list[str]): Array of campaign IDs.
            |   **stateFilter** (object): Filter by campaign state.
            |     **states** (list[str]): Array of states (``ENABLED``, ``PAUSED``, ``ARCHIVED``).
            |   **nameFilter** (object): Filter by name pattern.
            |     **name** (str): Name substring to match.
            | **sort** (object): Sort configuration.
            |   **field** (str): Sort field (``name``, ``createdAt``, ``updatedAt``).
            |   **order** (str): Sort order (``ASC``, ``DESC``).
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the list and its pagination.
            Response schema: ``CampaignsListResponse``.
            | **campaigns** (list): Array of campaign objects.
            |   Each: **campaignId** (str), **name** (str), **state** (str), **budget** (object),
            |     **startDate** (str), **endDate** (str), **createdAt** (str), **updatedAt** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adGroups', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        Creates ad groups in bulk.

        Request Body [Required]
            Media type: ``application/json``
            | **adGroups** (list[object]): Array of ad group objects to create. [required]
            |   Each object:
            |   | **name** (str): Ad group name. [required]
            |   | **campaignId** (str): Parent campaign identifier. [required]
            |   | **state** (str): Ad group state. Enum: ``ENABLED``, ``PAUSED``, ``ARCHIVED``. [required]
            |   | **bid** (object): Bid configuration. [required]
            |   |   **amount** (float): Bid amount. [required]
            |   |   **currency** (str): Currency code. [required]
            |   | **targeting** (object): Targeting criteria. [required]
            |   | **creativeIds** (list[str]): Array of creative IDs. [optional]
            |   | **frequencyCap** (object): Frequency capping settings. [optional]
            |   | **schedule** (object): Flight schedule. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per ad group.
            Response schema: ``AdGroupsCreateResponse``.
            | **adGroups** (list): Array of ad group results.
            |   Each: **adGroupId** (str), **status** (str), **errors** (list).
            | **requestId** (str): Request identifier.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adGroups', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        Updates ad groups in bulk.

        Request Body [Required]
            Media type: ``application/json``
            | **adGroups** (list[object]): Array of ad group objects to update. [required]
            |   Each object:
            |   | **adGroupId** (str): Ad group identifier. [required]
            |   | **name** (str): Ad group name. [optional]
            |   | **state** (str): Ad group state. Enum: ``ENABLED``, ``PAUSED``, ``ARCHIVED``. [optional]
            |   | **bid** (object): Bid configuration. [optional]
            |   |   **amount** (float), **currency** (str).
            |   | **targeting** (object): Targeting criteria. [optional]
            |   | **creativeIds** (list[str]): Array of creative IDs. [optional]
            |   | **frequencyCap** (object): Frequency capping settings. [optional]
            |   | **schedule** (object): Flight schedule. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``AdGroupsUpdateResponse``.
            | **adGroups** (list): Array of ad group results.
            |   Each: **adGroupId** (str), **status** (str), **errors** (list).
            | **requestId** (str): Request identifier.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        Lists ad groups. Read only.

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **adGroupIdFilter** (object): Filter by ad group IDs.
            |     **adGroupIds** (list[str]): Array of ad group IDs.
            |   **campaignIdFilter** (object): Filter by parent campaign ID.
            |     **campaignIds** (list[str]): Array of campaign IDs.
            |   **stateFilter** (object): Filter by ad group state.
            |     **states** (list[str]): Array of states (``ENABLED``, ``PAUSED``, ``ARCHIVED``).
            |   **nameFilter** (object): Filter by name pattern.
            |     **name** (str): Name substring to match.
            | **sort** (object): Sort configuration.
            |   **field** (str): Sort field (``name``, ``createdAt``, ``updatedAt``).
            |   **order** (str): Sort order (``ASC``, ``DESC``).
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the list and its pagination.
            Response schema: ``AdGroupsListResponse``.
            | **adGroups** (list): Array of ad group objects.
            |   Each: **adGroupId** (str), **name** (str), **campaignId** (str), **state** (str),
            |     **bid** (object), **targeting** (object), **createdAt** (str), **updatedAt** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)