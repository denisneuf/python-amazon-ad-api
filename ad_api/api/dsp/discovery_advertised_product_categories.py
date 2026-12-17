"""Discovery - Advertised Product Categories /dsp/v1/advertisedProductCategories/list.

Contract: Discovery - Advertised Product Categories - V1 3.0. One read route,
plain ``application/json``.

This is the one child of Discovery that declares **no account id header**: only
``ClientId`` and ``Scope``.

"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryAdvertisedProductCategories(Client):
    r"""Discovery - Advertised Product Categories - /dsp/v1/advertisedProductCategories

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-advertised-product-categories
    """

    @sp_endpoint('/dsp/v1/advertisedProductCategories/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_advertised_product_categories(self, **kwargs) -> ApiResponse:
        r"""
        Lists the advertised product categories. Read only.

        Operation ID: ``listAdvertisedProductCategoriesV1``

        Request Body (application/json, optional)
            Filter object for pagination and search.

            - **maxResults** (int): Page size. [optional]
            - **nextToken** (str): Pagination token from previous response. [optional]

        Query Parameters
            None.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): Advertiser account identifier.
            Content-Type: application/json (set automatically)
            Accept: application/json (set automatically)

        Returns
            ApiResponse: ``200`` with AdvertisedProductCategoriesListResponse.

            - **categories** (list): Array of category objects.

              Each category object:

              - **categoryId** (str): Category identifier.
              - **displayName** (str): Category display name.

            - **nextToken** (str): Pagination token for next page.
            - **totalResults** (int): Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
