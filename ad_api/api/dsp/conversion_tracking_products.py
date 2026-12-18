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

    Manages products tracked by campaign conversions. Uses plain ``application/json``.
    Requires ``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId``;
    ``Amazon-Advertising-API-Scope`` optional. ``selector`` chooses ``profile_id`` | ``account_id``.
    Read: **200**; Writes: **207** multi-status (one result per product).
    """

    @sp_endpoint('/dsp/v1/campaigns/{}/conversionTracking/products', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_conversion_tracking_products(self, campaignId, **kwargs) -> ApiResponse:
        r"""
        Lists the products a campaign conversion tracks. Read only.

        **campaignId** (str): The campaign identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Query Parameters

        .. list-table::
           :header-rows: 1
           :widths: 20 20 10 50

           * - Parameter
             - Type
             - Required
             - Description
           * - **maxResults**
             - int
             - No
             - Maximum results to return.
           * - **nextToken**
             - str
             - No
             - Pagination token from previous response.

        Returns
            ApiResponse: ``200``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **products**
                 - list
                 - Array of product objects.
               * - **products[].productId**
                 - str
                 - Product identifier.
               * - **products[].productName**
                 - str
                 - Product name.
               * - **products[].productType**
                 - str
                 - Product type.
               * - **products[].asin**
                 - str
                 - ASIN (Amazon Standard Identification Number).
               * - **products[].sku**
                 - str
                 - SKU (Stock Keeping Unit).
               * - **nextToken**
                 - str
                 - Pagination token for next page.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), campaignId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns/{}/conversionTracking/products', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_conversion_tracking_products(self, campaignId, **kwargs) -> ApiResponse:
        r"""
        Adds products to a campaign conversion.

        **campaignId** (str): The campaign identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **products**
                 - list[object]
                 - **Yes**
                 - Array of product objects to add.
               * - **products[].productId**
                 - str
                 - **Yes**
                 - Product identifier.
               * - **products[].productType**
                 - str
                 - **Yes**
                 - Product type (e.g., ``ASIN``, ``SKU``).

        Returns
            ApiResponse: **207** multi-status, one result per product.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **results**
                 - list
                 - Array of results (one per product).
               * - **results[].productId**
                 - str
                 - Product identifier.
               * - **results[].status**
                 - str
                 - Operation status (e.g., ``SUCCESS``, ``FAILED``).
               * - **results[].errors**
                 - list
                 - Error details if failed.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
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

        **campaignId** (str): The campaign identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **products**
                 - list[object]
                 - **Yes**
                 - Array of product objects to remove.
               * - **products[].productId**
                 - str
                 - **Yes**
                 - Product identifier.
               * - **products[].productType**
                 - str
                 - **Yes**
                 - Product type (e.g., ``ASIN``, ``SKU``).

        Returns
            ApiResponse: **207** multi-status, one result per product.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **results**
                 - list
                 - Array of results (one per product).
               * - **results[].productId**
                 - str
                 - Product identifier.
               * - **results[].status**
                 - str
                 - Operation status (e.g., ``SUCCESS``, ``FAILED``).
               * - **results[].errors**
                 - list
                 - Error details if failed.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), campaignId),
                             data=body, params=kwargs, headers=headers)