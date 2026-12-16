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

        Request Body [Required]
            Media type: ``application/json``
            | **frequencyGroupId** (str): Frequency group identifier. [required]
            | **advertiserIds** (list[str]): Array of advertiser IDs to associate. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **201**, with **no body**. Do not read the payload.
            Success indicates the association was created.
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

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **frequencyGroupIdFilter** (object): Filter by frequency group ID.
            |     **frequencyGroupIds** (list[str]): Array of frequency group IDs.
            |   **advertiserIdFilter** (object): Filter by advertiser IDs.
            |     **advertiserIds** (list[str]): Array of advertiser IDs.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, with the associations.
            Response schema: ``AdvertiserAssociationsListResponse``.
            | **associations** (list): Array of association objects.
            |   Each: **frequencyGroupId** (str), **advertiserId** (str),
            |     **status** (str), **errors** (list).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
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

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **frequencyGroupIdFilter** (object): Filter by frequency group ID. [required]
            |     **frequencyGroupIds** (list[str]): Array of frequency group IDs.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the eligible advertisers.
            Response schema: ``EligibleAdvertisersListResponse``.
            | **advertisers** (list): Array of advertiser objects.
            |   Each: **advertiserId** (str), **name** (str), **status** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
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

        Request Body [Required]
            Media type: ``application/json``
            | **frequencyGroupId** (str): Frequency group identifier. [required]
            | **campaignIds** (list[str]): Array of campaign IDs to associate. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **204**, with **no body**.
            Success indicates the association was created.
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

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **frequencyGroupIdFilter** (object): Filter by frequency group ID.
            |     **frequencyGroupIds** (list[str]): Array of frequency group IDs.
            |   **campaignIdFilter** (object): Filter by campaign IDs.
            |     **campaignIds** (list[str]): Array of campaign IDs.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, with the associations.
            Response schema: ``CampaignAssociationsListResponse``.
            | **associations** (list): Array of association objects.
            |   Each: **frequencyGroupId** (str), **campaignId** (str),
            |     **status** (str), **errors** (list).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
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

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **frequencyGroupIdFilter** (object): Filter by frequency group ID. [required]
            |     **frequencyGroupIds** (list[str]): Array of frequency group IDs.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the eligible campaigns.
            Response schema: ``EligibleCampaignsListResponse``.
            | **campaigns** (list): Array of campaign objects.
            |   Each: **campaignId** (str), **name** (str), **status** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)