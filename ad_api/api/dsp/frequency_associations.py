"""Frequency group associations /frequencyGroups/v1.

Contract: D16GFMApiFrequencyGroupAssociationV1 3.0, the *Frequency groups
associations* entry at the first level of *Amazon DSP*. Six routes in three
pairs: associate, list the associations, and list the candidates.

The success codes differ per operation and there are four of them: **201** on the
advertiser association, **204** on the campaign association (both with **no
body**), **207** on the two association lists, and **200** on the two candidate
lists.

Plain ``application/json``, and unlike its sibling Frequency groups, here all
three headers are **required**: ``Amazon-Advertising-API-ClientId``,
``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-AccountId``.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspFrequencyAssociations(Client):
    r"""Frequency group associations - /frequencyGroups/v1

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-frequency-group-association

    Manages frequency group associations with advertisers and campaigns.
    Plain ``application/json``. Requires all three headers: ``ClientId``,
    ``Scope``, ``AccountId``. ``selector`` chooses ``profile_id`` | ``account_id``.
    Advertiser associate: **201** no body. Campaign associate: **204** no body.
    Association lists: **207** multi-status. Candidate lists: **200**.
    """

    @sp_endpoint('/frequencyGroups/v1/advertiserAssociations', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def associate_advertisers(self, **kwargs) -> ApiResponse:
        r"""
        Associates frequency groups with advertisers.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **frequencyGroupId**
                 - str
                 - **Yes**
                 - Frequency group identifier.
               * - **advertiserIds**
                 - list[str]
                 - **Yes**
                 - Array of advertiser IDs to associate.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: **201**, with **no body**. Success indicates the association was created.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/advertiserAssociations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_advertiser_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists the advertiser associations. Read only.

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
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.frequencyGroupIdFilter**
                 - object
                 - No
                 - Filter by frequency group ID.
               * - **filters.frequencyGroupIdFilter.frequencyGroupIds**
                 - list[str]
                 - No
                 - Array of frequency group IDs.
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

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: **207** multi-status, with the associations.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **associations**
             - list
             - Array of association objects.
           * - **associations[].frequencyGroupId**
             - str
             - Frequency group identifier.
           * - **associations[].advertiserId**
             - str
             - Advertiser identifier.
           * - **associations[].status**
             - str
             - Association status.
           * - **associations[].errors**
             - list
             - Error objects if any.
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

    @sp_endpoint('/frequencyGroups/v1/advertisers/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_advertisers(self, **kwargs) -> ApiResponse:
        r"""
        Lists the advertisers a frequency group can be associated with. Read only.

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
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.frequencyGroupIdFilter**
                 - object
                 - **Yes**
                 - Filter by frequency group ID.
               * - **filters.frequencyGroupIdFilter.frequencyGroupIds**
                 - list[str]
                 - **Yes**
                 - Array of frequency group IDs.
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

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200``, with the eligible advertisers.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **advertisers**
             - list
             - Array of advertiser objects.
           * - **advertisers[].advertiserId**
             - str
             - Advertiser identifier.
           * - **advertisers[].name**
             - str
             - Advertiser name.
           * - **advertisers[].status**
             - str
             - Advertiser status.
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

    @sp_endpoint('/frequencyGroups/v1/campaignAssociations', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def associate_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Associates frequency groups with campaigns.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **frequencyGroupId**
                 - str
                 - **Yes**
                 - Frequency group identifier.
               * - **campaignIds**
                 - list[str]
                 - **Yes**
                 - Array of campaign IDs to associate.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: **204**, with **no body**. Success indicates the association was created.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/campaignAssociations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_campaign_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists the campaign associations. Read only.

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
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.frequencyGroupIdFilter**
                 - object
                 - No
                 - Filter by frequency group ID.
               * - **filters.frequencyGroupIdFilter.frequencyGroupIds**
                 - list[str]
                 - No
                 - Array of frequency group IDs.
               * - **filters.campaignIdFilter**
                 - object
                 - No
                 - Filter by campaign IDs.
               * - **filters.campaignIdFilter.campaignIds**
                 - list[str]
                 - No
                 - Array of campaign IDs.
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

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: **207** multi-status, with the associations.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **associations**
             - list
             - Array of association objects.
           * - **associations[].frequencyGroupId**
             - str
             - Frequency group identifier.
           * - **associations[].campaignId**
             - str
             - Campaign identifier.
           * - **associations[].status**
             - str
             - Association status.
           * - **associations[].errors**
             - list
             - Error objects if any.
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

    @sp_endpoint('/frequencyGroups/v1/campaigns/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Lists the campaigns a frequency group can be associated with. Read only.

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
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.frequencyGroupIdFilter**
                 - object
                 - **Yes**
                 - Filter by frequency group ID.
               * - **filters.frequencyGroupIdFilter.frequencyGroupIds**
                 - list[str]
                 - **Yes**
                 - Array of frequency group IDs.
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

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200``, with the eligible campaigns.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **campaigns**
             - list
             - Array of campaign objects.
           * - **campaigns[].campaignId**
             - str
             - Campaign identifier.
           * - **campaigns[].name**
             - str
             - Campaign name.
           * - **campaigns[].status**
             - str
             - Campaign status.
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