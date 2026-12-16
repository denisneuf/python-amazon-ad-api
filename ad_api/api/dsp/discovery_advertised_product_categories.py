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

        Request Body [Optional]
            Plain ``application/json`` filter object.
            | **maxResults** (int): Page size. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the categories.
            Response schema: ``AdvertisedProductCategoriesListResponse``.
            | **categories** (list): Array of category objects.
            |   Each: **categoryId** (str), **displayName** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
