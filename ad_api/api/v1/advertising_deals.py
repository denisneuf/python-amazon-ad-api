from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class AdvertisingDeals(Client):
    # Marked as the contract declares (AccountId and Scope); tested
    # 2026-12-28, only Scope answered, AccountId was rejected. Use
    # selector='profile_id'.
    r"""
    AdvertisingDeals(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - AdvertisingDeals endpoints

    An advertising deal is a negotiated agreement for inventory. The
    generic routes serve Amazon DSP; Sponsored Brands has its own ``/sb``
    routes, the only ones with a delete. Query on the generic route
    requires ``adProductFilter``.
    """

    @sp_endpoint('/adsApi/v1/query/advertisingDeals', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def query_advertising_deals(self, **kwargs) -> ApiResponse:
        r"""
        query_advertising_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query AdvertisingDeals (operationId: QueryAdvertisingDeal)

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse.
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

    @sp_endpoint('/adsApi/v1/create/advertisingDeals', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_advertising_deals(self, **kwargs) -> ApiResponse:
        r"""
        create_advertising_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create AdvertisingDeals (operationId: CreateAdvertisingDeal)

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse.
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

    @sp_endpoint('/adsApi/v1/update/advertisingDeals', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def update_advertising_deals(self, **kwargs) -> ApiResponse:
        r"""
        update_advertising_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Update AdvertisingDeals (operationId: UpdateAdvertisingDeal)

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse.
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

    @sp_endpoint('/adsApi/v1/query/advertisingDeals/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def query_sb_advertising_deals(self, **kwargs) -> ApiResponse:
        r"""
        query_sb_advertising_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query SB AdvertisingDeals (operationId: SBQueryAdvertisingDeal)

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse.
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

    @sp_endpoint('/adsApi/v1/create/advertisingDeals/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_sb_advertising_deals(self, **kwargs) -> ApiResponse:
        r"""
        create_sb_advertising_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create SB AdvertisingDeals (operationId: SBCreateAdvertisingDeal)

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse.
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

    @sp_endpoint('/adsApi/v1/update/advertisingDeals/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def update_sb_advertising_deals(self, **kwargs) -> ApiResponse:
        r"""
        update_sb_advertising_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Update SB AdvertisingDeals (operationId: SBUpdateAdvertisingDeal)

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse.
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

    @sp_endpoint('/adsApi/v1/delete/advertisingDeals/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def delete_sb_advertising_deals(self, **kwargs) -> ApiResponse:
        r"""
        delete_sb_advertising_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Delete SB AdvertisingDeals (operationId: SBDeleteAdvertisingDeal)

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse.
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
