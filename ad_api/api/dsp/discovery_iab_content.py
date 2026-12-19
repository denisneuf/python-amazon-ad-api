"""Discovery - IAB Content Categories /dsp/v1/iabContentCategories/list.

Contract: Discovery - IAB Content Categories - V1 3.0. One read route, and one
of the few that speaks a ``vnd`` type: ``vnd.dspiabcontentcategories.v<n>``.

``Amazon-Advertising-API-ClientId`` and ``Amazon-Advertising-API-Scope`` are
required; ``Amazon-Ads-AccountId`` is optional.

Success code: **200**.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryIabContentCategories(Client):
    r"""Discovery - IAB Content Categories - /dsp/v1/iabContentCategories

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-iab-content

    Discovers IAB content categories for DSP campaigns. Single POST route with
    vendor media type. Requires ``ClientId`` and ``Scope``; ``AccountId``
    optional. ``selector`` chooses ``profile_id`` | ``account_id``. Reads: **200**.
    """

    @sp_endpoint('/dsp/v1/iabContentCategories/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_iab_content_categories(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the IAB content categories a campaign can target. Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        **version** (str): Media type version, default ``"1"`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspiabcontentcategories.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **maxResults**
                 - int
                 - No
                 - Page size.
               * - **nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, optional): Advertiser account identifier.
        - **Content-Type**: application/vnd.dspiabcontentcategories.v{version}+json (set automatically)
        - **Accept**: application/vnd.dspiabcontentcategories.v{version}+json (set automatically)

        Returns

        ApiResponse: ``200`` with IabContentCategoriesListResponse.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **categories**
             - list
             - Array of category objects.
           * - **categories[].categoryId**
             - str
             - Category identifier.
           * - **categories[].displayName**
             - str
             - Category display name.
           * - **categories[].parentCategoryId**
             - str
             - Parent category identifier.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspiabcontentcategories.v' + version + '+json'
        headers = {'Accept': media_type,
                   'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)