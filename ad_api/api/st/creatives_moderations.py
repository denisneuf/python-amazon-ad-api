"""Sponsored TV /st/creatives/moderations.

Contract: Sponsored TV 3.0, ``/st/creatives/moderations``. Every route needs the profile
scope, so each one declares ``Amazon-Advertising-API-Scope``; the body media
type is ``stCreativesModerations.v<version>+json``.

``Prefer`` is not an identity header.
"""

from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class CreativesModerations(Client):
    r"""Sponsored TV - /st/creatives/moderations"""

    @sp_endpoint('/st/creatives/moderations/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_creatives_moderations(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Lists the moderation results of Sponsored TV creatives.

        Request Body [Optional]
            | **adGroupIdFilter**, **creativeIdFilter** (objects): each ``{"include": [...]}``.
            | **locale** (string): locale of the moderation text.
            | **maxResults** (int): 1 to 100.
            | **nextToken** (string): pagination token.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with the moderation results.
        """
        schema = 'application/vnd.stCreativesModerations.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers, **({'data': Utils.convert_body(body, False)} if body is not None else {}))

    @sp_endpoint('/st/creatives/moderations/policyViolations/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_creatives_moderations_policy_violations(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Lists the policy violations found in the moderation of Sponsored TV creatives.

        Request Body [Required]
            | **adGroupIdFilter**, **creativeIdFilter** (objects): each ``{"include": [...]}``.
            | **locale** (string): locale of the moderation text.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with the policy violations.
        """
        schema = 'application/vnd.stCreativesModerations.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)
