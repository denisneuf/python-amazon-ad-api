"""Sponsored TV /st/ads.

Contract: Sponsored TV 3.0, ``/st/ads``. Every route needs the profile
scope, so each one declares ``Amazon-Advertising-API-Scope``; the body media
type is ``stAd.v<version>+json``.

``Prefer`` is not an identity header. The contract allows
``include=extendedData`` on list and ``return=representation`` on create,
update and delete, optionally combined.
"""

from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Ads(Client):
    r"""Sponsored TV - /st/ads"""

    @sp_endpoint('/st/ads', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def create_ads(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Creates Sponsored TV ads.

        Request Body [Required]
            | **ads** (list): 1 to 100 ads.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation``, optionally with ``include=extendedData``. [optional]

        Returns
            ApiResponse with ``ads``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stAd.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/ads', method='PUT', headers=['Amazon-Advertising-API-Scope'])
    def update_ads(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Updates Sponsored TV ads.

        Request Body [Required]
            | **ads** (list): 1 to 100 ads, each with **adId**.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation``, optionally with ``include=extendedData``. [optional]

        Returns
            ApiResponse with ``ads``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stAd.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/ads/delete', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def delete_ads(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Deletes Sponsored TV ads. The ids travel in the **body**.

        Request Body [Required]
            | **adIdFilter** (object) [required]: ``{"include": [adId, ...]}``.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation``, optionally with ``include=extendedData``. [optional]

        Returns
            ApiResponse with ``ads``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stAd.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/ads/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_ads(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Lists Sponsored TV ads.

        Request Body [Optional]
            | **adIdFilter**, **adGroupIdFilter**, **campaignIdFilter**, **fullFunnelCampaignIdFilter** (objects): each ``{"include": [...]}``.
            | **stateFilter** (object): ``{"include": [ARCHIVED|ENABLED|PAUSED, ...]}``.
            | **maxResults** (int): 1 to 100.
            | **nextToken** (string): pagination token.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``include=extendedData``, optionally with ``return=representation``. [optional]

        Returns
            ApiResponse with the ads, ``nextToken`` and ``totalResults``.
        """
        schema = 'application/vnd.stAd.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers, **({'data': Utils.convert_body(body, False)} if body is not None else {}))
