"""Conversion Tracking - Products /dsp/v1/campaigns/{campaignId}/conversionTracking.

Contract: Campaign Conversion Tracking - Products - V1 3.0, a child of
*Campaign management*. Which products a campaign conversion tracks, always
scoped to one campaign through the path.

Plain ``application/json``, no version. ``Amazon-Advertising-API-ClientId`` and
``Amazon-Ads-AccountId`` are required, ``Scope`` is optional.

The read answers 200; both writes answer **207**, one result per product.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspConversionTrackingProducts(Client):
    r"""Conversion Tracking - Products - /dsp/v1/campaigns/{campaignId}/conversionTracking

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-ad-group-cvrtracking-products
    """

    @sp_endpoint('/dsp/v1/campaigns/{}/conversionTracking/products', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_conversion_tracking_products(self, campaignId, **kwargs) -> ApiResponse:
        r"""
        Lists the products a campaign conversion tracks. Read only.

        Path Parameters

        - ``campaignId`` (str): the campaign. [required]

        Query Params

        - ``maxResults``, ``nextToken``. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the products and the pagination.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), campaignId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns/{}/conversionTracking/products', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_conversion_tracking_products(self, campaignId, **kwargs) -> ApiResponse:
        r"""
        Adds products to a campaign conversion.

        Path Parameters

        - ``campaignId`` (str): the campaign. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per product.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), campaignId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns/{}/conversionTracking/products/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_conversion_tracking_products(self, campaignId, **kwargs) -> ApiResponse:
        r"""
        Removes products from a campaign conversion. A POST with ``/delete``,
        because the list travels in the body.

        Path Parameters

        - ``campaignId`` (str): the campaign. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), campaignId),
                             data=body, params=kwargs, headers=headers)
