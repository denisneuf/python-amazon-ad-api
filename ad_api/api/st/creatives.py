"""Sponsored TV /st/creatives.

Contract: Sponsored TV 3.0, ``/st/creatives``. Every route needs the profile
scope, so each one declares ``Amazon-Advertising-API-Scope``; the body media
type is ``stCreative.v<version>+json``.

``Prefer`` is not an identity header.
"""

from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Creatives(Client):
    r"""Sponsored TV - /st/creatives"""

    @sp_endpoint('/st/creatives', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def create_creatives(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Creates Sponsored TV creatives.

        Request Body [Required]
            | **creatives** (list): each one with **adGroupId**, **assetId** and **assetVersion**.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with ``creatives``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stCreative.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/creatives', method='PUT', headers=['Amazon-Advertising-API-Scope'])
    def update_creatives(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Updates Sponsored TV creatives.

        Request Body [Required]
            | **creatives** (list): each one with **creativeId**, **assetId** and **assetVersion**.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with ``creatives``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stCreative.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/creatives/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_creatives(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Lists Sponsored TV creatives.

        Request Body [Optional]
            | **adGroupIdFilter**, **creativeIdFilter**, **fullFunnelCampaignIdFilter** (objects): each ``{"include": [...]}``.
            | **maxResults** (int): 1 to 100.
            | **nextToken** (string): pagination token.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with the creatives, ``nextToken`` and ``totalResults``.
        """
        schema = 'application/vnd.stCreative.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers, **({'data': Utils.convert_body(body, False)} if body is not None else {}))
