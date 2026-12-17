"""Frequency groups /frequencyGroups/v1.

Contract: D16GFMApiFrequencyGroupV1 3.0 (Frequency groups) and
D16GFMApiFrequencyGroupAssociationV1 3.0 (Frequency group associations).
Ten operations over six paths: create, list, read, patch for frequency groups,
plus advertiser and campaign association management.

Plain ``application/json`` throughout: no ``vnd`` type and no version to build.

Required headers: ``Amazon-Advertising-API-Scope``, ``Amazon-Ads-AccountId``
Optional (list routes): ``Amazon-Advertising-API-Manager-Account``
Optional: ``Amazon-Advertising-API-ClientId`` (added by client)

Success codes: ``201`` create, ``200`` list/read, ``207`` list associations,
``204`` patch/update associations.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspFrequencyGroups(Client):
    r"""Frequency groups - /frequencyGroups/v1

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-frequency-group

    Manages frequency groups and their advertiser/campaign associations.
    Uses plain ``application/json`` (no vendor media type, no version).
    Requires ``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-AccountId`` headers.
    List routes also accept ``Amazon-Advertising-API-Manager-Account``.
    ``Amazon-Advertising-API-ClientId`` is sent by client automatically.
    Returns ``201`` (create), ``200`` (list/read), ``207`` (list associations),
    ``204`` (patch/update associations).
    """

    @sp_endpoint('/frequencyGroups/v1', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_frequency_group(self, **kwargs) -> ApiResponse:
        r"""
        Creates a frequency group.

        Keyword Args
            - **body** (dict): Frequency group definition (required)

              - **name** (str): Frequency group name. [required]
              - **ownerId** (str): Owner ID (DSP entity, manager account, or advertiser). [required]
              - **ownerType** (str): ``DSP_ENTITY``, ``MANAGER_ACCOUNT``, or ``ADVERTISER``. [required]
              - **frequencyCaps** (list): Array of frequency cap objects. [required]
                Each cap:
                - **maxImpressions** (int): Maximum impressions.
                - **timeUnit** (str): ``DAY``, ``WEEK``, or ``MONTH``.
                - **timeUnitCount** (int): Time unit count.
                - **type** (str): ``CAMPAIGN`` or ``ADVERTISER``.
              - **campaignIds** (list[str]): Campaign IDs to associate. [optional]
              - **advertiserIds** (list[str]): Advertiser IDs to associate. [optional]

        Returns
            ApiResponse: ``201`` created. Response schema: ``FrequencyGroupResponse``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **id**
                 - str
                 - Created frequency group ID.
               * - **name**
                 - str
                 - Frequency group name.
               * - **ownerId**
                 - str
                 - Owner ID.
               * - **ownerType**
                 - str
                 - Owner type.
               * - **frequencyCaps**
                 - list
                 - The frequency caps.
               * - **creationTime**
                 - str
                 - ISO timestamp.
               * - **lastUpdatedTime**
                 - str
                 - ISO timestamp.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_frequency_groups(self, **kwargs) -> ApiResponse:
        r"""
        Lists frequency groups. Read only, ``POST`` because filters go in the body.

        This is the only route of the family that also accepts
        ``Amazon-Advertising-API-Manager-Account``.

        Keyword Args
            - **body** (dict): Filter object. [optional]

              - **ownerId** (str): Filter by owner ID. [optional]
              - **ownerType** (str): Filter by owner type. [optional]
              - **nameFilter** (str): Filter by name (partial match). [optional]
              - **maxResults** (int): Page size [1,100], default 20. [optional]
              - **nextToken** (str): Pagination token. [optional]

        Returns
            ApiResponse: ``200``. Response schema: ``FrequencyGroupListResponse``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **frequencyGroups**
                 - list
                 - Array of ``FrequencyGroupResponse`` objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **FrequencyGroupResponse** object:
            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **id**
                 - str
                 - Frequency group ID.
               * - **name**
                 - str
                 - Frequency group name.
               * - **ownerId**
                 - str
                 - Owner ID.
               * - **ownerType**
                 - str
                 - Owner type.
               * - **frequencyCaps**
                 - list
                 - Array of frequency cap objects.
               * - **creationTime**
                 - str
                 - ISO timestamp.
               * - **lastUpdatedTime**
                 - str
                 - ISO timestamp.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_frequency_group(self, frequencyGroupId, **kwargs) -> ApiResponse:
        r"""
        Reads one frequency group. Read only.

        Keyword Args
            - **frequencyGroupId** (str): The frequency group ID (path parameter, required)

        Returns
            ApiResponse: ``200``. Response schema: ``FrequencyGroupResponse``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **id**
                 - str
                 - Frequency group ID.
               * - **name**
                 - str
                 - Frequency group name.
               * - **ownerId**
                 - str
                 - Owner ID.
               * - **ownerType**
                 - str
                 - Owner type (``DSP_ENTITY``, ``MANAGER_ACCOUNT``, ``ADVERTISER``).
               * - **frequencyCaps**
                 - list
                 - Array of frequency cap objects.
               * - **creationTime**
                 - str
                 - ISO timestamp.
               * - **lastUpdatedTime**
                 - str
                 - ISO timestamp.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/json'
        headers = {'Accept': media_type}
        path = fill_query_params(kwargs.pop('path'), frequencyGroupId)
        return self._request(path, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/{}', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_frequency_group(self, frequencyGroupId, **kwargs) -> ApiResponse:
        r"""
        Updates a frequency group. ``PATCH`` on the same path as read.

        Keyword Args
            - **frequencyGroupId** (str): The frequency group ID (path parameter, required)
            - **body** (dict): Partial update payload (required)

              - **name** (str): New name. [optional]
              - **frequencyCaps** (list): New frequency caps array (replaces all). [optional]
                Each cap:
                - **maxImpressions** (int): Maximum impressions.
                - **timeUnit** (str): ``DAY``, ``WEEK``, or ``MONTH``.
                - **timeUnitCount** (int): Time unit count.
                - **type** (str): ``CAMPAIGN`` or ``ADVERTISER``.

        Returns
            ApiResponse: ``204`` No Content. **No response body**.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        path = fill_query_params(kwargs.pop('path'), frequencyGroupId)
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(path, data=body, params=kwargs, headers=headers)

    # ------------------------------------------------------------------
    # Advertiser Associations
    # ------------------------------------------------------------------

    @sp_endpoint('/frequencyGroups/v1/advertiserAssociations', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_frequency_group_advertiser_associations(self, **kwargs) -> ApiResponse:
        r"""
        Updates advertiser associations for frequency groups. Replaces all existing
        associations for the specified advertisers with the provided list.

        Keyword Args
            - **body** (dict): Association request (required)

              - **frequencyGroupAdvertiserAssociations** (list): Array of association objects. [required, min 1, max 100]
                Each object:
                - **advertiserId** (str): Advertiser identifier. [required]
                - **frequencyGroupIds** (list[str]): Complete list of frequency group IDs to associate.
                  Max 20 per advertiser. Empty list removes all associations for that advertiser.

        Returns
            ApiResponse: ``201`` Created. **No response body**.


        Error responses: ``400`` (invalid request), ``403`` (not authorized), ``404`` (frequency group not found).
        """
        media_type = 'application/json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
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

        This route also accepts ``Amazon-Advertising-API-Manager-Account``.

        Keyword Args
            - **body** (dict): Filter object. [optional]

              - **advertiserIds** (list[str]): Filter by advertiser IDs. Max 100. [optional]
              - **frequencyGroupIds** (list[str]): Filter by frequency group IDs. Max 100. [optional]
              - **includeTransitiveAssociations** (bool): Include transitive associations.
                An advertiser is transitively associated if one of its campaigns is
                directly associated to the frequency group. Default ``false``. [optional]
              - **maxResults** (int): Page size [1,200], default 20. [optional]
              - **nextToken** (str): Pagination token from previous response. [optional]

        Returns
            ApiResponse: ``207`` Multi-Status. Response schema: ``listFrequencyGroupAdvertiserAssociationsV1ResponseContent``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **associations**
                 - list
                 - Array of association objects.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Association** object:
            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **advertiser.advertiserId**
                 - str
                 - Advertiser identifier.
               * - **advertiser.advertiserName**
                 - str
                 - Advertiser name.
               * - **entityId**
                 - str
                 - Entity ID.
               * - **entityName**
                 - str
                 - Entity name.
               * - **frequencyGroup.id**
                 - str
                 - Frequency group ID.
               * - **frequencyGroup.name**
                 - str
                 - Frequency group name.
               * - **frequencyGroup.ownerId**
                 - str
                 - Owner ID.
               * - **frequencyGroup.ownerType**
                 - str
                 - Owner type.
               * - **isTransitiveAssociation**
                 - bool
                 - Whether this is a transitive association.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/advertisers/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_advertisers_frequency_group_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists advertisers and their associated frequency groups. Read only.

        This route also accepts ``Amazon-Advertising-API-Manager-Account``.

        Keyword Args
            - **body** (dict): Filter object. [optional]

              - **advertiserNameFilter** (str): Filter by advertiser name (partial match). [optional]
              - **frequencyGroupIdFilter** (str): Extract advertiser IDs from this frequency group.
                Empty string queries all advertisers in the requesting entity. [optional]
              - **maxResults** (int): Page size [1,100], default 20. [optional]
              - **nextToken** (str): Pagination token. [optional]

        Returns
            ApiResponse: ``200``. Response schema: ``listAdvertisersFrequencyGroupAssociationsV1ResponseContent``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **advertisers**
                 - list
                 - Array of advertiser objects.
               * - **entityId**
                 - str
                 - Requesting entity ID.
               * - **maxResults**
                 - int
                 - Page size used.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **resultCount**
                 - int
                 - Number of items returned.

            **Advertiser** object:
            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **advertiser.advertiserId**
                 - str
                 - Advertiser identifier.
               * - **advertiser.advertiserName**
                 - str
                 - Advertiser name.
               * - **frequencyGroup.frequencyGroupIds**
                 - list[str]
                 - Associated frequency group IDs.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    # ------------------------------------------------------------------
    # Campaign Associations
    # ------------------------------------------------------------------

    @sp_endpoint('/frequencyGroups/v1/campaignAssociations', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_frequency_group_campaign_associations(self, **kwargs) -> ApiResponse:
        r"""
        Updates campaign associations for frequency groups. Replaces existing
        associations for the specified campaigns.

        Keyword Args
            - **body** (dict): Association request (required)

              - **frequencyGroupCampaignAssociations** (list): Array of association objects. [required, min 1, max 2000]
                Each object:
                - **campaignId** (str): Campaign identifier. [required]
                - **frequencyGroupId** (str): Frequency group ID (for DSP advertiser-owned groups). [optional]
                - **frequencyGroups** (list): Frequency groups (for DSP entity/Manager Account groups). [optional]
                  Max 3 items, each with **id** (str).
                  Either ``frequencyGroupId`` OR ``frequencyGroups`` must be provided, not both.
                  Empty ``frequencyGroupId`` or empty ``frequencyGroups`` list removes all associations for that campaign.

        Returns
            ApiResponse: ``204`` No Content. **No response body**.


        Error responses: ``400`` (invalid request), ``403`` (not authorized), ``404`` (frequency group not found).
        """
        media_type = 'application/json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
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

        This route also accepts ``Amazon-Advertising-API-Manager-Account``.

        Keyword Args
            - **body** (dict): Filter object. [optional]

              - **campaignIds** (list[str]): Filter by campaign IDs. Max 100. [optional]
              - **frequencyGroupIds** (list[str]): Filter by frequency group IDs. Max 100. [optional]
              - **includeTransitiveAssociations** (bool): Include transitive associations.
                A campaign is transitively associated if its advertiser is directly
                associated to the frequency group. Default ``false``. [optional]
              - **maxResults** (int): Page size [1,100], default 20. [optional]
              - **nextToken** (str): Pagination token from previous response. [optional]

        Returns
            ApiResponse: ``207`` Multi-Status. Response schema: ``listFrequencyGroupCampaignAssociationsV1ResponseContent``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **associations**
                 - list
                 - Array of association objects.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Association** object:
            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **campaign.advertiserId**
                 - str
                 - Advertiser ID.
               * - **campaign.id**
                 - str
                 - Campaign ID.
               * - **campaign.name**
                 - str
                 - Campaign name.
               * - **entityId**
                 - str
                 - Entity ID.
               * - **entityName**
                 - str
                 - Entity name.
               * - **frequencyGroup.id**
                 - str
                 - Frequency group ID.
               * - **frequencyGroup.name**
                 - str
                 - Frequency group name.
               * - **frequencyGroup.ownerId**
                 - str
                 - Owner ID.
               * - **frequencyGroup.ownerType**
                 - str
                 - Owner type.
               * - **isTransitiveAssociation**
                 - bool
                 - Whether this is a transitive association.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/campaigns/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_campaigns_frequency_group_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists campaigns and their associated frequency groups for a specific advertiser.

        This route also accepts ``Amazon-Advertising-API-Manager-Account``.

        Keyword Args
            - **body** (dict): Filter object. [optional]

              - **advertiserIdFilter** (str): Advertiser identifier. Required for meaningful results. [optional*]
              - **campaignNameFilter** (str): Filter by campaign name (partial match). [optional]
              - **frequencyGroupIdFilter** (str): Extract associations from this frequency group. [optional]
              - **includeTransitiveAssociations** (bool): Include transitive associations. Default ``false``. [optional]
              - **maxResults** (int): Page size [1,100], default 20. [optional]
              - **nextToken** (str): Pagination token. [optional]

        Returns
            ApiResponse: ``200``. Response schema: ``listCampaignsFrequencyGroupAssociationsV1ResponseContent``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **advertiserId**
                 - str
                 - Advertiser ID filtered on.
               * - **associations**
                 - list
                 - Array of campaign association objects.
               * - **maxResults**
                 - int
                 - Page size used.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **resultCount**
                 - int
                 - Number of items returned.

            **Campaign Association** object:
            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **campaign.advertiserId**
                 - str
                 - Advertiser ID.
               * - **campaign.campaignId**
                 - str
                 - Campaign ID.
               * - **campaign.campaignName**
                 - str
                 - Campaign name.
               * - **campaign.availableForFGAssociation**
                 - bool
                 - Whether available for FG association.
               * - **campaign.causeForAssociationUnavailability**
                 - array
                 - Reasons if unavailable.
               * - **campaign.deliveryStatus**
                 - str
                 - Delivery status.
               * - **campaign.frequency.maxImpressions**
                 - int
                 - Max impressions.
               * - **campaign.frequency.timeUnit**
                 - str
                 - Time unit.
               * - **campaign.frequency.timeUnitCount**
                 - int
                 - Time unit count.
               * - **campaign.frequency.type**
                 - str
                 - Frequency type.
               * - **campaign.kpi**
                 - object
                 - KPI data.
               * - **frequencyGroup.frequencyGroupId**
                 - str
                 - Frequency group ID (advertiser-owned).
               * - **frequencyGroups**
                 - list
                 - Array of frequency groups (entity/manager-owned, max 3).
                   Each: **id**, **name**, **ownerId**, **ownerType**, **isTransitiveAssociation**.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)