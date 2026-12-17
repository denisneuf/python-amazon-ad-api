"""Deal advertiser permissions /dsp/inventory/deals/{dealId}/advertiserPermissions.

Contract: Deal Advertiser Permissions 3.0. Eight operations over seven paths,
all scoped to one deal.

**Four success codes:** ``201`` on the create, ``207`` on the two bulk writes,
``200`` on the reads, and ``200`` **with no body** on the two DELETEs.

``ClientId`` and ``Scope`` are required, and **there is no account id header**.
The media types have capital letters: ``dspDealAdvertiserPermissionsResource``.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDealAdvertiserPermissions(Client):
    r"""Deal advertiser permissions - /dsp/inventory/deals/{dealId}/advertiserPermissions

    Documentation: https://advertising.amazon.com/API/docs/en-us/deal-advertiser-permissions

    Manages advertiser permissions on a specific deal. No ``Amazon-Ads-AccountId`` header.
    Requires ``Amazon-Advertising-API-Scope`` and ``Amazon-Advertising-API-ClientId``.
    Media types use capital letters: ``dspDealAdvertiserPermissionsResource``,
    ``dspAdvertiserListResource``, ``dspDealRecommendedAdvertiser``.
    """

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def get_permissions(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the advertiser permissions of a deal. Read only.

        **dealId** (str): The deal identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspDealAdvertiserPermissionsResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **permissions**
                 - object
                 - Permission settings.
               * - **permissions.advertiserIds**
                 - list[str]
                 - Array of permitted advertiser IDs.
               * - **permissions.permissionType**
                 - str
                 - Permission type (e.g., ``ALLOW``, ``DENY``).
               * - **dealId**
                 - str
                 - Deal identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspDealAdvertiserPermissionsResource.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_permissions(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Grants advertiser permissions on a deal. Answers 201 with no body.

        **dealId** (str): The deal identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspDealAdvertiserPermissionsResource.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **advertiserIds**
                 - list[str]
                 - **Yes**
                 - Array of advertiser IDs to grant permissions.
               * - **permissionType**
                 - str
                 - **Yes**
                 - Permission type. Enum: ``ALLOW``, ``DENY``.

        Returns
            ApiResponse: **201 Created**, with **no body**.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspDealAdvertiserPermissionsResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions', method='DELETE',
                 headers=['Amazon-Advertising-API-Scope'])
    def delete_permissions(self, dealId, **kwargs) -> ApiResponse:
        r"""
        Removes the advertiser permissions of a deal.

        **dealId** (str): The deal identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Returns
            ApiResponse: ``200``, with **no body**.

        Error responses: ``400``, ``401``, ``403``, ``404``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions/advertiserList', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_deal_advertisers(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the advertisers permitted on a deal. Read only.

        **dealId** (str): The deal identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Query Parameters
            - **pageSize** (int): Page size [1,1000], default 100. [optional]
            - **nextToken** (str): Pagination token from previous response. [optional]

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspAdvertiserListResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **advertisers**
                 - list
                 - Array of advertiser objects.
               * - **advertisers[].advertiserId**
                 - str
                 - Advertiser identifier.
               * - **advertisers[].name**
                 - str
                 - Advertiser name.
               * - **advertisers[].permissionType**
                 - str
                 - Permission type (``ALLOW``, ``DENY``).
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **totalResults**
                 - int
                 - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspAdvertiserListResource.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions/advertiserList', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_deal_advertisers(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Replaces the advertiser list of a deal.

        **dealId** (str): The deal identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspAdvertiserListResource.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **advertisers**
                 - list[object]
                 - **Yes**
                 - Array of advertiser objects to set.
               * - **advertisers[].advertiserId**
                 - str
                 - **Yes**
                 - Advertiser identifier.
               * - **advertisers[].permissionType**
                 - str
                 - **Yes**
                 - Permission type. Enum: ``ALLOW``, ``DENY``.

        Returns
            ApiResponse: **207** multi-status. Response media type: ``application/vnd.dspAdvertiserListResource.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **advertisers**
                 - list
                 - Array of update results.
               * - **advertisers[].advertiserId**
                 - str
                 - Advertiser identifier.
               * - **advertisers[].status**
                 - str
                 - Update status.
               * - **advertisers[].errors**
                 - list
                 - Error details if any.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspAdvertiserListResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions/recommendedAdvertiser/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_recommended_advertisers(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the advertisers Amazon recommends for a deal. Read only.

        **dealId** (str): The deal identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspDealRecommendedAdvertiser.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **maxResults**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspDealRecommendedAdvertiser.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **recommendedAdvertisers**
                 - list
                 - Array of recommended advertiser objects.
               * - **recommendedAdvertisers[].advertiserId**
                 - str
                 - Advertiser identifier.
               * - **recommendedAdvertisers[].name**
                 - str
                 - Advertiser name.
               * - **recommendedAdvertisers[].recommendationReason**
                 - str
                 - Reason for recommendation.
               * - **nextToken**
                 - str
                 - Pagination token.
               * - **totalResults**
                 - int
                 - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspDealRecommendedAdvertiser.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions/recommendedAdvertisers', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_recommended_advertisers(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Applies recommended advertisers to a deal.

        **dealId** (str): The deal identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspDealRecommendedAdvertiser.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **advertiserIds**
                 - list[str]
                 - **Yes**
                 - Array of recommended advertiser IDs to apply.

        Returns
            ApiResponse: **207** multi-status. Response media type: ``application/vnd.dspDealRecommendedAdvertiser.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **advertisers**
                 - list
                 - Array of update results.
               * - **advertisers[].advertiserId**
                 - str
                 - Advertiser identifier.
               * - **advertisers[].status**
                 - str
                 - Update status.
               * - **advertisers[].errors**
                 - list
                 - Error details if any.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspDealRecommendedAdvertiser.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions/recommendedAdvertisers', method='DELETE',
                 headers=['Amazon-Advertising-API-Scope'])
    def delete_recommended_advertisers(self, dealId, **kwargs) -> ApiResponse:
        r"""
        Clears the recommended advertisers of a deal.

        **dealId** (str): The deal identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Returns
            ApiResponse: ``200``, with **no body**.

        Error responses: ``400``, ``401``, ``403``, ``404``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             params=kwargs, headers=headers)