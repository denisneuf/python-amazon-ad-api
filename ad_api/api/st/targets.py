"""Sponsored TV /st/targets.

Contract: Sponsored TV 3.0, ``/st/targets``. Every route needs the profile
scope, so each one declares ``Amazon-Advertising-API-Scope``; the body media
type is ``stTargetingClause.v<version>+json``.

``Prefer`` is not an identity header. The contract allows
``include=extendedData`` on list and ``return=representation`` on create,
update and delete, optionally combined.
"""

from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Targets(Client):
    r"""Sponsored TV - /st/targets"""

    @sp_endpoint('/st/targets', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def create_targets(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Creates Sponsored TV targeting clauses.

        Request Body [Required]
            | **targetingClauses** (list): each one with **adGroupId** and **expression**.
              The contract also declares a ``bid`` on the clause, marked deprecated: bids live at ad group level.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation``, optionally with ``include=extendedData``. [optional]

        Returns
            ApiResponse with ``targetingClauses``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stTargetingClause.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/targets', method='PUT', headers=['Amazon-Advertising-API-Scope'])
    def update_targets(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Updates Sponsored TV targeting clauses.

        Request Body [Required]
            | **targetingClauses** (list): each one with **targetId** and **state**; ``bid`` is deprecated.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation``, optionally with ``include=extendedData``. [optional]

        Returns
            ApiResponse with ``targetingClauses``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stTargetingClause.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/targets/delete', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def delete_targets(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Deletes Sponsored TV targeting clauses. The ids travel in the **body**.

        Request Body [Required]
            | **targetIdFilter** (object) [required]: ``{"include": [targetId, ...]}``.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``return=representation``, optionally with ``include=extendedData``. [optional]

        Returns
            ApiResponse with ``targetingClauses``: ``success`` and ``error`` lists.
        """
        schema = 'application/vnd.stTargetingClause.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/st/targets/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_targets(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Lists Sponsored TV targeting clauses.

        Request Body [Optional]
            | **adGroupIdFilter**, **campaignIdFilter**, **fullFunnelCampaignIdFilter** (objects): each ``{"include": [...]}``.
            | **maxResults** (int): 1 to 100.
            | **nextToken** (string): pagination token.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``prefer`` (str): ``include=extendedData``, optionally with ``return=representation``. [optional]

        Returns
            ApiResponse with the targeting clauses, ``nextToken`` and ``totalResults``.
        """
        schema = 'application/vnd.stTargetingClause.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        if prefer:
            headers.update({'Prefer': prefer})
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers, **({'data': Utils.convert_body(body, False)} if body is not None else {}))
