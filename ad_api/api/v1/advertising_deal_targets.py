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

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit, advertiser_campaign_view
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

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit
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

        Delete advertisingDealTarget

        Request Body [Required]
            | **advertisingDealTargetIds** (list<string>) : [optional] 1..1000 items

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1000 items
            | **success** (list<SBAdvertisingDealTargetMultiStatusSuccess>) : [optional] 0..1000 items
                | **advertisingDealTarget** (SBAdvertisingDealTarget) : [required]
                    | **advertisingDealId** (string) : [required] A unique identifier for the deal associated with the target.
                    | **advertisingDealTargetId** (string) : [required] A unique identifier for a deal target.
                    | **targetDetails** (SBAdvertisingDealTargetDetails) : [required]
                    | **targetType** (SBAdvertisingDealTargetType) : [required] Enum [ BRANDED_KEYWORD ]
                | **index** (int) : [required] range 0..999; int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit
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
