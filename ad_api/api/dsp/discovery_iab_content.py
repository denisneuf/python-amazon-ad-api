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

        Operation ID: ``listIabContentCategoriesV1``

        Request Body (application/vnd.dspiabcontentcategories.v{version}+json, optional)
            Filter object for pagination.

            - **maxResults** (int): Page size. [optional]
            - **nextToken** (str): Pagination token from previous response. [optional]

        Query Parameters
            None.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): Advertiser account identifier.
            Content-Type: application/vnd.dspiabcontentcategories.v{version}+json (set automatically)
            Accept: application/vnd.dspiabcontentcategories.v{version}+json (set automatically)

        Keyword Args

            - **version** (str): Media type version (default: "1"). [optional]
            - **selector** (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse: ``200`` with IabContentCategoriesListResponse.

            - **categories** (list): Array of category objects.

              Each category object:

              - **categoryId** (str): Category identifier.
              - **displayName** (str): Category display name.
              - **parentCategoryId** (str): Parent category identifier.

            - **nextToken** (str): Pagination token for next page.
            - **totalResults** (int): Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspiabcontentcategories.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
