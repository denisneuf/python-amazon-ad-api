"""Discovery - Advertised Product Categories /dsp/v1/advertisedProductCategories/list.

Contract: Discovery - Advertised Product Categories - V1 3.0. One read route,
plain ``application/json``.

This is the one child of Discovery that declares **no account id header**: only
``Amazon-Advertising-API-ClientId`` and ``Amazon-Advertising-API-Scope``.

Success code: **200**.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryAdvertisedProductCategories(Client):
    r"""Discovery - Advertised Product Categories - /dsp/v1/advertisedProductCategories

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-advertised-product-categories

    Discovers advertised product categories for DSP campaigns. Single POST route
    with plain ``application/json``. Only ``ClientId`` and ``Scope`` required;
    **no** ``AccountId`` header. ``selector`` chooses ``profile_id`` | ``account_id``.
    Reads: **200**.
    """

    @sp_endpoint('/dsp/v1/advertisedProductCategories/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_advertised_product_categories(self, **kwargs) -> ApiResponse:
        r"""
        Lists the advertised product categories. Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/json``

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
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200`` with AdvertisedProductCategoriesListResponse.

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
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)