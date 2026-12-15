"""Frequency groups /frequencyGroups/v1.

Contract: D16GFMApiFrequencyGroupV1 3.0 (Frequency groups) and
D16GFMApiFrequencyGroupAssociationV1 3.0 (Frequency group associations).
Ten operations over six paths: create, list, read, patch for frequency groups,
plus advertiser and campaign association management.

Plain ``application/json`` throughout: no ``vnd`` type and no version to build.

Headers are all optional except the client id: ``Amazon-Advertising-API-Scope``,
``Amazon-Ads-AccountId`` and, on the list only,
``Amazon-Ads-Manager-AccountId``. The three the client knows are declared, so
``selector`` decides which travels.

Success codes differ per operation: ``201`` on create, ``200`` on list and read,
``207`` on list associations, ``204`` on patch and update associations.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspFrequencyGroups(Client):
    r"""Frequency groups - /frequencyGroups/v1

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-frequency-group
    """

    @sp_endpoint('/frequencyGroups/v1', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def create_frequency_group(self, **kwargs) -> ApiResponse:
        r"""
        Creates a frequency group.

        Request Body [Required]
            The frequency group definition. Schema: ``FrequencyGroupCreateRequest``.
            | **name** (str): The frequency group name. [required]
            | **ownerId** (str): Owner ID (DSP entity, manager account, or advertiser). [required]
            | **ownerType** (str): ``DSP_ENTITY``, ``MANAGER_ACCOUNT``, or ``ADVERTISER``. [required]
            | **frequencyCaps** (list): Array of frequency cap objects. [required]
            |   Each cap: **maxImpressions** (int), **timeUnit** (``DAY``, ``WEEK``, ``MONTH``),
            |   **timeUnitCount** (int), **type** (``CAMPAIGN`` or ``ADVERTISER``).
            | **campaignIds** (list[str]): Campaign IDs to associate. [optional]
            | **advertiserIds** (list[str]): Advertiser IDs to associate. [optional]

        Returns
            ApiResponse, ``201`` created. Response schema: ``FrequencyGroupResponse``.
            | **id** (str): Created frequency group ID.
            | **name** (str): Frequency group name.
            | **ownerId** (str): Owner ID.
            | **ownerType** (str): Owner type.
            | **frequencyCaps** (list): The frequency caps.
            | **creationTime** (str): ISO timestamp.
            | **lastUpdatedTime** (str): ISO timestamp.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_frequency_groups(self, **kwargs) -> ApiResponse:
        r"""
        Lists the frequency groups. Read only, ``POST`` because the filters go in
        the body.

        Request Body [Optional]
            Schema: ``FrequencyGroupListRequest``.
            | **ownerId** (str): Filter by owner ID. [optional]
            | **ownerType** (str): Filter by owner type. [optional]
            | **nameFilter** (str): Filter by name (partial match). [optional]
            | **maxResults** (int): Page size [1,100], default 20. [optional]
            | **nextToken** (str): Pagination token. [optional]

        Returns
            ApiResponse, ``200``. Response schema: ``FrequencyGroupListResponse``.
            | **frequencyGroups** (list): Array of ``FrequencyGroupResponse`` objects.
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.

        Note
            This is the only route of the family that also accepts
            ``Amazon-Ads-Manager-AccountId``.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def get_frequency_group(self, frequencyGroupId, **kwargs) -> ApiResponse:
        r"""
        Reads one frequency group. Read only.

        Path Parameters

        - ``frequencyGroupId`` (str): the group. [required]

        Returns
            ApiResponse, ``200``. Response schema: ``FrequencyGroupResponse``.
            | **id** (str): Frequency group ID.
            | **name** (str): Frequency group name.
            | **ownerId** (str): Owner ID.
            | **ownerType** (str): Owner type (``DSP_ENTITY``, ``MANAGER_ACCOUNT``, ``ADVERTISER``).
            | **frequencyCaps** (list): Array of frequency cap objects.
            | **creationTime** (str): ISO timestamp.
            | **lastUpdatedTime** (str): ISO timestamp.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), frequencyGroupId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/{}', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def update_frequency_group(self, frequencyGroupId, **kwargs) -> ApiResponse:
        r"""
        Updates a frequency group. A ``PATCH`` on the same path the read uses.

        Path Parameters

        - ``frequencyGroupId`` (str): the group. [required]

        Request Body [Required]
            Partial update payload. Schema: ``FrequencyGroupUpdateRequest``.
            | **name** (str): New name. [optional]
            | **frequencyCaps** (list): New frequency caps array (replaces all). [optional]
            |   Each cap: **maxImpressions** (int), **timeUnit** (``DAY``/``WEEK``/``MONTH``),
            |   **timeUnitCount** (int), **type** (``CAMPAIGN``/``ADVERTISER``).

        Returns
            ApiResponse, **204**, with **no body**. Do not read the payload here.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), frequencyGroupId),
                             data=body, params=kwargs, headers=headers)

    # ------------------------------------------------------------------
    # Advertiser Associations
    # ------------------------------------------------------------------

    @sp_endpoint('/frequencyGroups/v1/advertiserAssociations', method='PUT',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def update_frequency_group_advertiser_associations(self, **kwargs) -> ApiResponse:
        r"""
        Updates advertiser associations for frequency groups. Replaces all existing
        associations for the specified advertisers with the provided list.

        Request Body [Required]
            Schema: ``UpdateFrequencyGroupAdvertiserAssociationRequestContentV1``.
            | **frequencyGroupAdvertiserAssociations** (list): Array of association objects. [required, min 1, max 100]
            |   Each object:
            |     - **advertiserId** (str): The advertiser identifier. [required]
            |     - **frequencyGroupIds** (list[str]): List of frequency group IDs to associate.
            |       Represents the COMPLETE list after the operation (replaces existing).
            |       Max 20 per advertiser. Empty list removes all associations for that advertiser.

        Returns
            ApiResponse, ``201`` created. No response body.

        Errors
            400: Invalid request body or advertiser not found.
            403: Not authorized to associate these advertisers.
            404: Frequency group not found.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/advertiserAssociations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_frequency_group_advertiser_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists frequency group to advertiser associations. Read only, ``POST`` because
        filters go in the body.

        Request Body [Optional]
            Schema: ``ListFrequencyGroupAdvertiserAssociationRequestContentV1``.
            | **advertiserIds** (list[str]): Filter by advertiser IDs. Max 100. [optional]
            | **frequencyGroupIds** (list[str]): Filter by frequency group IDs. Max 100. [optional]
            | **includeTransitiveAssociations** (bool): Include transitive associations.
            |   An advertiser is transitively associated if one of its campaigns is
            |   directly associated to the frequency group. Default ``false``. [optional]
            | **maxResults** (int): Page size [1,200], default 20. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Returns
            ApiResponse, ``207`` multi-status. Response schema: ``listFrequencyGroupAdvertiserAssociationsV1ResponseContent``.
            | **associations** (list): Array of association objects.
            |   Each: **advertiser** (``advertiserId``, ``advertiserName``),
            |   **entityId** (str), **entityName** (str),
            |   **frequencyGroup** (``id``, ``name``, ``ownerId``, ``ownerType``),
            |   **isTransitiveAssociation** (bool).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.

        Note
            This route also accepts ``Amazon-Ads-Manager-AccountId``.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/advertisers/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_advertisers_frequency_group_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists advertisers and their associated frequency groups. Read only.

        Request Body [Optional]
            Schema: ``ListAdvertisersFrequencyGroupAssociationsRequestContentV1``.
            | **advertiserNameFilter** (str): Filter by advertiser name (partial match). [optional]
            | **frequencyGroupIdFilter** (str): Extract advertiser IDs from this frequency group.
            |   Empty string queries all advertisers in the requesting entity. [optional]
            | **maxResults** (int): Page size [1,100], default 20. [optional]
            | **nextToken** (str): Pagination token. [optional]

        Returns
            ApiResponse, ``200``. Response schema: ``listAdvertisersFrequencyGroupAssociationsV1ResponseContent``.
            | **advertisers** (list): Array of advertiser objects.
            |   Each: **advertiser** (``advertiserId``, ``advertiserName``),
            |   **frequencyGroup** (``frequencyGroupIds`` array).
            | **entityId** (str): Requesting entity ID.
            | **maxResults** (int): Page size used.
            | **nextToken** (str): Pagination token.
            | **resultCount** (int): Number of items returned.

        Note
            This route also accepts ``Amazon-Ads-Manager-AccountId``.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    # ------------------------------------------------------------------
    # Campaign Associations
    # ------------------------------------------------------------------

    @sp_endpoint('/frequencyGroups/v1/campaignAssociations', method='PUT',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def update_frequency_group_campaign_associations(self, **kwargs) -> ApiResponse:
        r"""
        Updates campaign associations for frequency groups. Replaces existing
        associations for the specified campaigns.

        Request Body [Required]
            Schema: ``UpdateFrequencyGroupAssociationsRequestContentV1``.
            | **frequencyGroupCampaignAssociations** (list): Array of association objects. [required, min 1, max 2000]
            |   Each object:
            |     - **campaignId** (str): The campaign identifier. [required]
            |     - **frequencyGroupId** (str): Frequency group ID (for DSP advertiser-owned groups). [optional*]
            |     - **frequencyGroups** (list): Frequency groups (for DSP entity/Manager Account groups). [optional*]
            |       Max 3 items, each with **id** (str).
            |     *Either ``frequencyGroupId`` OR ``frequencyGroups`` must be provided, not both.
            |       Empty ``frequencyGroupId`` or empty ``frequencyGroups`` list removes all associations for that campaign.

        Returns
            ApiResponse, **204**, with **no body**.

        Errors
            400: Invalid request body, campaign not found, or both frequencyGroupId and frequencyGroups provided.
            403: Not authorized to associate these campaigns.
            404: Frequency group not found.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/campaignAssociations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_frequency_group_campaign_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists frequency group to campaign associations. Read only, ``POST`` because
        filters go in the body.

        Request Body [Optional]
            Schema: ``ListFrequencyGroupAssociationRequestContentV1``.
            | **campaignIds** (list[str]): Filter by campaign IDs. Max 100. [optional]
            | **frequencyGroupIds** (list[str]): Filter by frequency group IDs. Max 100. [optional]
            | **includeTransitiveAssociations** (bool): Include transitive associations.
            |   A campaign is transitively associated if its advertiser is directly
            |   associated to the frequency group. Default ``false``. [optional]
            | **maxResults** (int): Page size [1,100], default 20. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Returns
            ApiResponse, ``207`` multi-status. Response schema: ``listFrequencyGroupCampaignAssociationsV1ResponseContent``.
            | **associations** (list): Array of association objects.
            |   Each: **campaign** (``advertiserId``, ``id``, ``name``),
            |   **entityId** (str), **entityName** (str),
            |   **frequencyGroup** (``id``, ``name``, ``ownerId``, ``ownerType``),
            |   **isTransitiveAssociation** (bool).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.

        Note
            This route also accepts ``Amazon-Ads-Manager-AccountId``.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/campaigns/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_campaigns_frequency_group_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists campaigns and their associated frequency groups for a specific advertiser.

        Request Body [Optional]
            Schema: ``ListCampaignsFrequencyGroupAssociationsRequestContentV1``.
            | **advertiserIdFilter** (str): The advertiser identifier. Required for meaningful results. [optional*]
            | **campaignNameFilter** (str): Filter by campaign name (partial match). [optional]
            | **frequencyGroupIdFilter** (str): Extract associations from this frequency group. [optional]
            | **includeTransitiveAssociations** (bool): Include transitive associations. Default ``false``. [optional]
            | **maxResults** (int): Page size [1,100], default 20. [optional]
            | **nextToken** (str): Pagination token. [optional]

        Returns
            ApiResponse, ``200``. Response schema: ``listCampaignsFrequencyGroupAssociationsV1ResponseContent``.
            | **advertiserId** (str): The advertiser ID filtered on.
            | **associations** (list): Array of campaign association objects.
            |   Each: **campaign** (``advertiserId``, ``campaignId``, ``campaignName``,
            |   ``availableForFGAssociation`` (bool), ``causeForAssociationUnavailability`` (array),
            |   ``deliveryStatus``, ``frequency`` (``maxImpressions``, ``timeUnit``, ``timeUnitCount``, ``type``),
            |   ``kpi``), **frequencyGroup** (``frequencyGroupId`` for advertiser-owned),
            |   **frequencyGroups** (array of ``id``, ``name``, ``ownerId``, ``ownerType``, ``isTransitiveAssociation``
            |   for entity/manager-owned, max 3).
            | **maxResults** (int): Page size used.
            | **nextToken** (str): Pagination token.
            | **resultCount** (int): Number of items returned.

        Note
            This route also accepts ``Amazon-Ads-Manager-AccountId``.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)