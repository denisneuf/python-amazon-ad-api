"""Sponsored TV /st/locations.

Contract: Sponsored TV 3.0, ``/st/locations``. Every route needs the profile
scope, so each one declares ``Amazon-Advertising-API-Scope``; the body media
type is ``stLocation.v<version>+json``.

``Prefer`` is not an identity header.
"""

from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Locations(Client):
    r"""Sponsored TV - /st/locations"""

    @sp_endpoint('/st/locations', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def create_locations(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Creates Sponsored TV locations.

        Request Body [Required]
            | **locations** (list): each one with **adGroupId** and **locationId**, the Amazon Common Identifier.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with ``locations``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stLocation.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/locations/delete', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def delete_locations(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Deletes Sponsored TV locations. The ids travel in the **body**.

        Request Body [Required]
            | **locationExpressionIdFilter** (object) [required]: ``{"include": [...]}``.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with ``locations``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stLocation.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/locations/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_locations(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Lists Sponsored TV locations.

        Request Body [Optional]
            | **adGroupIdFilter**, **campaignIdFilter**, **locationExpressionIdFilter** (objects): each ``{"include": [...]}``.
            | **maxResults** (int): 1 to 1000.
            | **nextToken** (string): pagination token.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with the locations, ``nextToken`` and ``totalResults``.
        """
        schema = 'application/vnd.stLocation.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers, **({'data': Utils.convert_body(body, False)} if body is not None else {}))
