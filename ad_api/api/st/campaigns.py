"""Sponsored TV /st/campaigns.

Contract: Sponsored TV 3.0, ``/st/campaigns``. Every route needs the profile
scope, so each one declares ``Amazon-Advertising-API-Scope``; the body media
type is ``stCampaign.v<version>+json``.

``Prefer`` is not an identity header. The contract allows
``include=extendedData`` on list and ``return=representation`` on create,
update and delete, optionally combined.
"""

from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Campaigns(Client):
    r"""Sponsored TV - /st/campaigns"""

    @sp_endpoint('/st/campaigns', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def create_campaigns(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Creates Sponsored TV campaigns.

        Request Body [Required]
            | **campaigns** (list): 1 to 100 campaigns.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation``, optionally with ``include=extendedData``. [optional]

        Returns
            ApiResponse with ``campaigns``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stCampaign.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/campaigns', method='PUT', headers=['Amazon-Advertising-API-Scope'])
    def update_campaigns(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Updates Sponsored TV campaigns.

        Request Body [Required]
            | **campaigns** (list): 1 to 100 campaigns, each with **campaignId**.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation``, optionally with ``include=extendedData``. [optional]

        Returns
            ApiResponse with ``campaigns``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stCampaign.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/campaigns/delete', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def delete_campaigns(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Deletes Sponsored TV campaigns. The ids travel in the **body**.

        Request Body [Required]
            | **campaignIdFilter** (object) [required]: ``{"include": [campaignId, ...]}``.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation``, optionally with ``include=extendedData``. [optional]

        Returns
            ApiResponse with ``campaigns``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stCampaign.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/campaigns/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_campaigns(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Lists Sponsored TV campaigns.

        Request Body [Optional]
            | **campaignIdFilter**, **fullFunnelCampaignIdFilter** (objects): each ``{"include": [...]}``.
            | **nameFilter** (object): ``{"include": [...], "queryTermMatchType": BROAD_MATCH|EXACT_MATCH}``.
            | **stateFilter**, **targetingTypeFilter**: each ``{"include": [...]}``.
            | **maxResults** (int): 1 to 100.
            | **nextToken** (string): pagination token.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``include=extendedData``, optionally with ``return=representation``. [optional]

        Returns
            ApiResponse with the campaigns, ``nextToken`` and ``totalResults``.
        """
        schema = 'application/vnd.stCampaign.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers, **({'data': Utils.convert_body(body, False)} if body is not None else {}))
