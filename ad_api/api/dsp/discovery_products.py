"""Discovery - Product and Product Category /dsp/v1 and /dsp/v2.

Contract: Discovery - Product and Product Category 3.0, the first child of
*Discovery*. Four read routes, two generations side by side.

**The two generations are not the same shape:** ``v1`` speaks
``vnd.dspproductcategories`` and ``vnd.dspproducts``, while ``v2`` speaks plain
``application/json``. The path carries the version, not the media type, which is
why there is no ``version`` argument here: ``v1`` and ``v2`` are separate
methods with their own paths.

``ClientId`` and ``Amazon-Ads-AccountId`` are required, ``Scope`` is optional.

"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryProducts(Client):
    r"""Discovery - Product and Product Category - /dsp/v1 and /dsp/v2

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-category-discovery

    Discovers targetable product categories and products for DSP campaigns.
    Two API generations: v1 (vendor media types with version) and v2 (plain
    ``application/json``). Path carries generation: ``/dsp/v1/`` vs ``/dsp/v2/``.
    Requires ``ClientId`` and ``AccountId``; ``Scope`` optional. ``selector``
    chooses ``profile_id`` | ``account_id``. Reads: **200**.
    """

    @sp_endpoint('/dsp/v1/productCategories/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_product_categories(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the product categories a campaign can target. Version 1 of the route.

        Request Body [Optional]
            Media type: ``application/vnd.dspproductcategories.v{version}+json``
            | **filters** (object): Filter criteria. [optional]
            |   **categoryIdFilter** (object): Filter by category IDs.
            |     **categoryIds** (list[str]): Array of category IDs.
            |   **nameFilter** (object): Filter by name pattern.
            |     **name** (str): Name substring to match.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``version`` (str): media type version, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the categories.
            Response schema: ``ProductCategoriesListResponse`` (media type:
            ``application/vnd.dspproductcategories.v{version}+json``).
            | **categories** (list): Array of category objects.
            |   Each: **categoryId** (str), **name** (str), **parentCategoryId** (str),
            |     **level** (int), **status** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspproductcategories.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/products/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_products(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the products a campaign can target. Version 1 of the route.

        Request Body [Optional]
            Media type: ``application/vnd.dspproducts.v{version}+json``
            | **filters** (object): Filter criteria. [optional]
            |   **productIdFilter** (object): Filter by product IDs.
            |     **productIds** (list[str]): Array of product IDs.
            |   **categoryIdFilter** (object): Filter by category IDs.
            |     **categoryIds** (list[str]): Array of category IDs.
            |   **nameFilter** (object): Filter by name pattern.
            |     **name** (str): Name substring to match.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``version`` (str): media type version, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the products.
            Response schema: ``ProductsListResponse`` (media type:
            ``application/vnd.dspproducts.v{version}+json``).
            | **products** (list): Array of product objects.
            |   Each: **productId** (str), **name** (str), **categoryId** (str),
            |     **description** (str), **imageUrl** (str), **status** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspproducts.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v2/productCategories/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_product_categories_v2(self, **kwargs) -> ApiResponse:
        r"""
        Lists the product categories. Version 2 speaks plain ``application/json``:
        no ``vnd`` and no version, unlike the v1 route above.

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **categoryIdFilter** (object): Filter by category IDs.
            |     **categoryIds** (list[str]): Array of category IDs.
            |   **nameFilter** (object): Filter by name pattern.
            |     **name** (str): Name substring to match.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the categories.
            Response schema: ``ProductCategoriesV2ListResponse``.
            | **categories** (list): Array of category objects.
            |   Each: **categoryId** (str), **name** (str), **parentCategoryId** (str),
            |     **level** (int), **status** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v2/products/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_products_v2(self, **kwargs) -> ApiResponse:
        r"""
        Lists the products. Version 2 speaks plain ``application/json``.

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **productIdFilter** (object): Filter by product IDs.
            |     **productIds** (list[str]): Array of product IDs.
            |   **categoryIdFilter** (object): Filter by category IDs.
            |     **categoryIds** (list[str]): Array of category IDs.
            |   **nameFilter** (object): Filter by name pattern.
            |     **name** (str): Name substring to match.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the products.
            Response schema: ``ProductsV2ListResponse``.
            | **products** (list): Array of product objects.
            |   Each: **productId** (str), **name** (str), **categoryId** (str),
            |     **description** (str), **imageUrl** (str), **status** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)