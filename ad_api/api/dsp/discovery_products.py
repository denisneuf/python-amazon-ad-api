"""Discovery - Product and Product Category /dsp/v1 and /dsp/v2.

Contract: Discovery - Product and Product Category 3.0, the first child of
*Discovery*. Four read routes, two generations side by side.

**The two generations are not the same shape:** ``v1`` speaks
``vnd.dspproductcategories`` and ``vnd.dspproducts``, while ``v2`` speaks plain
``application/json``. The path carries the version, not the media type, which is
why there is no ``version`` argument here: ``v1`` and ``v2`` are separate
methods with their own paths.

``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId`` are required,
``Amazon-Advertising-API-Scope`` is optional.

Success codes: **200** on all routes.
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

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        **version** (str): Media type version, default ``"1"`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspproductcategories.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.categoryIdFilter**
                 - object
                 - No
                 - Filter by category IDs.
               * - **filters.categoryIdFilter.categoryIds**
                 - list[str]
                 - No
                 - Array of category IDs.
               * - **filters.nameFilter**
                 - object
                 - No
                 - Filter by name pattern.
               * - **filters.nameFilter.name**
                 - str
                 - No
                 - Name substring to match.
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.pageSize**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, optional): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Advertiser account identifier.
        - **Content-Type**: application/vnd.dspproductcategories.v{version}+json (set automatically)
        - **Accept**: application/vnd.dspproductcategories.v{version}+json (set automatically)

        Returns

        ApiResponse: ``200``, with the categories.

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
           * - **categories[].name**
             - str
             - Category name.
           * - **categories[].parentCategoryId**
             - str
             - Parent category identifier.
           * - **categories[].level**
             - int
             - Category level in hierarchy.
           * - **categories[].status**
             - str
             - Category status.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproductcategories.v' + version + '+json'
        headers = {'Accept': media_type,
                   'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/products/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_products(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the products a campaign can target. Version 1 of the route.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        **version** (str): Media type version, default ``"1"`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspproducts.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.productIdFilter**
                 - object
                 - No
                 - Filter by product IDs.
               * - **filters.productIdFilter.productIds**
                 - list[str]
                 - No
                 - Array of product IDs.
               * - **filters.categoryIdFilter**
                 - object
                 - No
                 - Filter by category IDs.
               * - **filters.categoryIdFilter.categoryIds**
                 - list[str]
                 - No
                 - Array of category IDs.
               * - **filters.nameFilter**
                 - object
                 - No
                 - Filter by name pattern.
               * - **filters.nameFilter.name**
                 - str
                 - No
                 - Name substring to match.
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.pageSize**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, optional): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Advertiser account identifier.
        - **Content-Type**: application/vnd.dspproducts.v{version}+json (set automatically)
        - **Accept**: application/vnd.dspproducts.v{version}+json (set automatically)

        Returns

        ApiResponse: ``200``, with the products.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **products**
             - list
             - Array of product objects.
           * - **products[].productId**
             - str
             - Product identifier.
           * - **products[].name**
             - str
             - Product name.
           * - **products[].categoryId**
             - str
             - Category identifier.
           * - **products[].description**
             - str
             - Product description.
           * - **products[].imageUrl**
             - str
             - Product image URL.
           * - **products[].status**
             - str
             - Product status.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspproducts.v' + version + '+json'
        headers = {'Accept': media_type,
                   'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v2/productCategories/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_product_categories_v2(self, **kwargs) -> ApiResponse:
        r"""
        Lists the product categories. Version 2 speaks plain ``application/json``:
        no ``vnd`` and no version, unlike the v1 route above.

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
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.categoryIdFilter**
                 - object
                 - No
                 - Filter by category IDs.
               * - **filters.categoryIdFilter.categoryIds**
                 - list[str]
                 - No
                 - Array of category IDs.
               * - **filters.nameFilter**
                 - object
                 - No
                 - Filter by name pattern.
               * - **filters.nameFilter.name**
                 - str
                 - No
                 - Name substring to match.
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.pageSize**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, optional): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Advertiser account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200``, with the categories.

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
           * - **categories[].name**
             - str
             - Category name.
           * - **categories[].parentCategoryId**
             - str
             - Parent category identifier.
           * - **categories[].level**
             - int
             - Category level in hierarchy.
           * - **categories[].status**
             - str
             - Category status.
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

    @sp_endpoint('/dsp/v2/products/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_products_v2(self, **kwargs) -> ApiResponse:
        r"""
        Lists the products. Version 2 speaks plain ``application/json``.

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
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.productIdFilter**
                 - object
                 - No
                 - Filter by product IDs.
               * - **filters.productIdFilter.productIds**
                 - list[str]
                 - No
                 - Array of product IDs.
               * - **filters.categoryIdFilter**
                 - object
                 - No
                 - Filter by category IDs.
               * - **filters.categoryIdFilter.categoryIds**
                 - list[str]
                 - No
                 - Array of category IDs.
               * - **filters.nameFilter**
                 - object
                 - No
                 - Filter by name pattern.
               * - **filters.nameFilter.name**
                 - str
                 - No
                 - Name substring to match.
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.pageSize**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, optional): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Advertiser account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200``, with the products.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **products**
             - list
             - Array of product objects.
           * - **products[].productId**
             - str
             - Product identifier.
           * - **products[].name**
             - str
             - Product name.
           * - **products[].categoryId**
             - str
             - Category identifier.
           * - **products[].description**
             - str
             - Product description.
           * - **products[].imageUrl**
             - str
             - Product image URL.
           * - **products[].status**
             - str
             - Product status.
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