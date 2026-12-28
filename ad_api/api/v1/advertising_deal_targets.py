from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class AdvertisingDealTargets(Client):
    r"""
    AdvertisingDealTargets(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - AdvertisingDealTargets endpoints (Sponsored Brands)

    An advertising deal target is what an advertising deal points at. This
    entity only exists for Sponsored Brands: its routes carry the ``/sb``
    suffix and its operationIds the ``SB`` prefix, even in the All Ad
    Products contract. The only target type is ``BRANDED_KEYWORD``.
    """

    @sp_endpoint('/adsApi/v1/query/advertisingDealTargets/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def query_advertising_deal_targets(self, **kwargs) -> ApiResponse:
        r"""
        query_advertising_deal_targets(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query AdvertisingDealTargets (operationId: SBQueryAdvertisingDealTarget)

        Request Body [Required]
            | **advertisingDealIdFilter** (dict) [required]
                | **include** (list<string>) [required] advertising deal identifiers
            | **maxResults** (int) [optional] Maximum number of records in the response
            | **nextToken** (string) [optional] Token to navigate to the next page

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse. ``payload`` holds ``advertisingDealTargets`` and ``nextToken``.
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(
            kwargs.pop('path'),
            data=Utils.convert_body(kwargs.pop('body'), False),
            params=kwargs,
            headers=headers,
        )

    @sp_endpoint('/adsApi/v1/create/advertisingDealTargets/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_advertising_deal_targets(self, **kwargs) -> ApiResponse:
        r"""
        create_advertising_deal_targets(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create AdvertisingDealTargets (operationId: SBCreateAdvertisingDealTarget)

        Request Body
            | **advertisingDealTargets** (list) [optional]

              Each element:
                | **advertisingDealId** (string) [required] the advertising deal
                | **targetType** (string) [required] Enum [ BRANDED_KEYWORD ]
                | **targetDetails** (dict) [required]
                    | **brandedKeyword** (string) [required]

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse, 207 MultiStatus with per-item ``success`` / ``error``.
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(
            kwargs.pop('path'),
            data=Utils.convert_body(kwargs.pop('body'), False),
            params=kwargs,
            headers=headers,
        )

    @sp_endpoint('/adsApi/v1/delete/advertisingDealTargets/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def delete_advertising_deal_targets(self, **kwargs) -> ApiResponse:
        r"""
        delete_advertising_deal_targets(body: dict) -> ApiResponse

        Amazon Ads API v1 - Delete AdvertisingDealTargets (operationId: SBDeleteAdvertisingDealTarget)

        Request Body
            | **advertisingDealTargetIds** (list<string>) [optional]

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse, 207 MultiStatus with per-item ``success`` / ``error``.
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(
            kwargs.pop('path'),
            data=Utils.convert_body(kwargs.pop('body'), False),
            params=kwargs,
            headers=headers,
        )
