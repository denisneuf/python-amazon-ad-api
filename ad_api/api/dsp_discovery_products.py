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
    """

    @sp_endpoint('/dsp/v1/productCategories/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_product_categories(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the product categories a campaign can target. Version 1 of the route.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the categories.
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

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the products.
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

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the categories.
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

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the products.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
