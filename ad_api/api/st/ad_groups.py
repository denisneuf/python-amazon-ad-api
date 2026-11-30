"""Sponsored TV ad groups.

Contract: Sponsored TV 3.0, ``/st/adGroups``. Every route needs the profile
scope, so each one declares ``Amazon-Advertising-API-Scope``; the body media
type is ``application/vnd.stAdGroup.v<version>+json``.

``Prefer`` is not an identity header. The contract allows
``include=extendedData`` on list and ``return=representation`` on create,
update and delete, optionally combined. The parameter takes the value as text
and the caller decides.
"""

from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class AdGroups(Client):
    r"""Sponsored TV - AdGroups"""

    @sp_endpoint('/st/adGroups', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def create_ad_groups(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Creates Sponsored TV ad groups.

        Request Body [Required]
            | **adGroups** (list): 1 to 100 ad groups. Each one carries:
                | **campaignId** (string) [required]: the Campaign the ad group belongs to.
                | **name** (string) [required]: 1 to 255 characters.
                | **state** (string) [required]: ENABLED or PAUSED.
                | **defaultBid** (object) [optional]: ``{"bid": number}``, used when no bid is given.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation`` to get the full objects back,
          optionally ``return=representation,include=extendedData``. [optional]

        Returns
            ApiResponse with ``adGroups``: ``success`` and ``error`` lists, so one
            call can accept some entries and refuse others. Check both.
        """
        schema = 'application/vnd.stAdGroup.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/adGroups', method='PUT', headers=['Amazon-Advertising-API-Scope'])
    def update_ad_groups(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Updates Sponsored TV ad groups.

        Request Body [Required]
            | **adGroups** (list): 1 to 100 ad groups. Each one carries:
                | **adGroupId** (string) [required]
                | **name** (string) [optional]: 1 to 255 characters.
                | **state** (string) [optional]: ENABLED or PAUSED.
                | **defaultBid** (object) [optional]: ``{"bid": number}``.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation``, optionally with
          ``include=extendedData``. [optional]

        Returns
            ApiResponse with ``adGroups``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stAdGroup.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/adGroups/delete', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def delete_ad_groups(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Deletes Sponsored TV ad groups. The ids travel in the **body**.

        Request Body [Required]
            | **adGroupIdFilter** (object) [required]: ``{"include": [adGroupId, ...]}``,
              1 to 100 ids.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation``, optionally with
          ``include=extendedData``. [optional]

        Returns
            ApiResponse with ``adGroups``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stAdGroup.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/adGroups/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_ad_groups(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Lists Sponsored TV ad groups.

        Request Body [Optional]
            | **adGroupIdFilter** (object): ``{"include": [...]}``, 1 to 100 ids.
            | **campaignIdFilter** (object): ``{"include": [...]}``, 1 to 100 ids.
            | **fullFunnelCampaignIdFilter** (object): ``{"include": [...]}``, 1 to 100 ids.
            | **nameFilter** (object): ``{"include": [...], "queryTermMatchType": BROAD_MATCH|EXACT_MATCH}``.
            | **stateFilter** (object): ``{"include": [ARCHIVED|ENABLED|PAUSED, ...]}``, 1 to 10 values.
            | **maxResults** (int): 1 to 100, defaults to the maximum page size.
            | **nextToken** (string): pagination token from a previous answer.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``include=extendedData``, optionally with
          ``return=representation``. [optional]

        Returns
            ApiResponse with the ad groups, ``nextToken`` and ``totalResults``.
        """
        schema = 'application/vnd.stAdGroup.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers, **({'data': Utils.convert_body(body, False)} if body is not None else {}))
