"""Targetable entities /targetableEntities.

Contract: Targetable Entities 3.0. Two ``POST`` routes sharing one media type,
``application/vnd.Mindreader.TargetableEntitiesResource.v<n>+json``, for the same
body and the same answer. It is the first child of *Discovery*, next to
*Locations*.

The contract lists ``Amazon-Advertising-API-ClientId`` as required and both
``Amazon-Advertising-API-Scope`` and ``Amazon-Advertising-AccountId``, without
the ``-API-`` in the name, as optional. The scope is what identifies the
account here.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class TargetableEntities(Client):
    r"""Targetable entities - /targetableEntities

    Documentation: https://advertising.amazon.com/API/docs/en-us/targetable-entities
    """

    @sp_endpoint('/targetableEntities/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_targetable_entities(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the audiences, categories and category audiences one can target
        with a given ad product. Read only.

        Request Body, all optional
            | **adProduct** (str): ``SPONSORED_BRANDS``, ``SPONSORED_DISPLAY``,
            |   ``SPONSORED_PRODUCTS`` or ``SPONSORED_TELEVISION``.
            | **locale** (str): underscore form, such as ``es_ES``. This family
            |   is not hyphenated, unlike moderation.
            | **maxResults** (int): from 1 to 250.
            | **nextToken** (str): token from a previous answer.
            | **parentBrowseNodeIdFilter** (list): up to 1000 parent browse node
            |   ids.
            | **pathsFilter** (list of lists): each inner list is one path
            |   hierarchy, such as ``[["Audience Category"]]``.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]

        Returns
            ApiResponse with ``targetableEntities`` and ``nextToken``. Each
            entry carries ``targetType`` (``AUDIENCE``, ``CONTENT_CATEGORY``,
            ``PRODUCT_CATEGORY`` or ``PRODUCT_CATEGORY_AUDIENCE``), ``path``,
            the display name and, for an audience, its ``audienceId`` and the
            tooltip the UI shows.
        """
        media_type = ('application/vnd.Mindreader.TargetableEntitiesResource.v'
                      + version + '+json')
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/targetableEntities/paths/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_targetable_entity_paths(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Walks the category tree and returns the children of the paths given.
        Read only.

        Request Body [Required]
            | **adProduct** (str): the same enum as the list.

        Request Body [Optional]
            | **locale** (str): underscore form, such as ``es_ES``.
            | **pathsFilter** (list of lists): up to ten paths, each of up to
            |   ten levels, such as ``[["Audience Category"]]``.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]

        Returns
            ApiResponse with ``paths``, a list of paths, and ``totalResults``.
            An unknown entry answers ``200`` with ``paths: []`` and
            ``totalResults: 0``, which is not an error.
        """
        media_type = ('application/vnd.Mindreader.TargetableEntitiesResource.v'
                      + version + '+json')
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
