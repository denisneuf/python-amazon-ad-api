"""Discovery - IAB Content Categories /dsp/v1/iabContentCategories/list.

Contract: Discovery - IAB Content Categories - V1 3.0. One read route, and one
of the few that speaks a ``vnd`` type: ``vnd.dspiabcontentcategories.v<n>``.

``ClientId`` and ``Scope`` are required; no account id header.

"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryIabContentCategories(Client):
    r"""Discovery - IAB Content Categories - /dsp/v1/iabContentCategories

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-iab-content
    """

    @sp_endpoint('/dsp/v1/iabContentCategories/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_iab_content_categories(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the IAB content categories a campaign can target. Read only.

        Request Body [Optional]
            Media type: ``application/vnd.dspiabcontentcategories.v{version}+json``
            | **maxResults** (int): Page size. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the categories.
            Response schema: ``IabContentCategoriesListResponse``.
            | **categories** (list): Array of category objects.
            |   Each: **categoryId** (str), **displayName** (str), **parentCategoryId** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspiabcontentcategories.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
