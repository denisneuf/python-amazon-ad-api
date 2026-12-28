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

        Query advertising deals with filters

        Request Body [Required]
            | **adProductFilter** (AdvertisingDealAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] Enum [ AMAZON_DSP ] 1..1 items
            | **advertisingDealIdFilter** (AdvertisingDealAdvertisingDealIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..1000 items
            | **broadcastersFilter** (AdvertisingDealBroadcastersFilter) : [optional]
                | **include** (list<string>) : [required] 1..100 items
            | **countryCodeFilter** (AdvertisingDealCountryCodeFilter) : [optional]
                | **include** (list<CountryCode>) : [required] Enum [ IN ] 1..1 items
            | **creationDateTimeRangeFilter** (AdvertisingDealCreationDateTimeRangeFilter) : [optional]
                | **include** (list<DateTimeRange>) : [required] 1..1 items
                    | **max** (string) : [optional] The maximum (inclusive) date time of the range. date-time
                    | **min** (string) : [optional] The minimum (inclusive) date time of the range. date-time
            | **dealTypeFilter** (AdvertisingDealAdvertisingDealTypeFilter) : [optional]
                | **include** (list<AdvertisingDealType>) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED ] 1..10 items
            | **endDateTimeRangeFilter** (AdvertisingDealEndDateTimeRangeFilter) : [optional]
                | **include** (list<DateTimeRange>) : [required] 1..1 items
                    | **max** (string) : [optional] The maximum (inclusive) date time of the range. date-time
                    | **min** (string) : [optional] The minimum (inclusive) date time of the range. date-time
            | **exchangeDealIdFilter** (AdvertisingDealExchangeDealIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..1000 items
            | **exchangeIdFilter** (AdvertisingDealExchangeIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..1000 items
            | **leaguesFilter** (AdvertisingDealLeaguesFilter) : [optional]
                | **include** (list<string>) : [required] 1..100 items
            | **marketplaceDealFilter** (AdvertisingDealMarketplaceDealFilter) : [optional]
                | **include** (list<bool>) : [required] 1..1 items
            | **maxResults** (int) : [optional] default 1000; range 1..10000; int32
            | **nameFilter** (AdvertisingDealNameFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items
                | **queryTermMatchType** (AdvertisingDealNameFilterType) : [required] Enum [ EXACT_MATCH ]
            | **nextToken** (string) : [optional]
            | **priceRangeFilter** (AdvertisingDealPriceRangeFilter) : [optional]
                | **include** (list<MonetaryRange>) : [required] 1..1 items
                    | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, CNY, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, PLN, SAR, SEK, SGD, TRY, USD ]
                    | **max** (float) : [optional] The maximum (inclusive) monetary value of the range. double
                    | **min** (float) : [optional] The minimum (inclusive) monetary value of the range. double
            | **priceTypeFilter** (AdvertisingDealAdvertisingDealPriceTypeFilter) : [optional]
                | **include** (list<AdvertisingDealPriceType>) : [required] Enum [ FIXED_CPM, FIXED_PRICE, FLOOR_RATE ] 1..10 items
            | **sort** (list<AdvertisingDealSortOption>) : [optional] 0..8 items
                | **by** (AdvertisingDealSortOptionsFields) : [required] Specify which field to order by. Enum [ advertisingDealId, creationDateTime, dealType, endDateTime, exchangeDealId, name, price, startDateTime ]
                | **direction** (SortDirection) : [optional] Enum [ ASCENDING, DESCENDING ]
            | **sportsFilter** (AdvertisingDealSportsFilter) : [optional]
                | **include** (list<string>) : [required] 1..100 items
            | **startDateTimeRangeFilter** (AdvertisingDealStartDateTimeRangeFilter) : [optional]
                | **include** (list<DateTimeRange>) : [required] 1..1 items
                    | **max** (string) : [optional] The maximum (inclusive) date time of the range. date-time
                    | **min** (string) : [optional] The minimum (inclusive) date time of the range. date-time
            | **statusFilter** (AdvertisingDealStatusFilter) : [optional]
                | **include** (list<AdvertisingDealStatus>) : [required] 1..10 items
                    | **status** (AdvertisingDealStatusEnum) : [required] Enum [ ACTIVE, ENDED, PAUSED, SCHEDULED ]
            | **supplyInventoryTypesFilter** (AdvertisingDealSupplyInventoryTypeFilter) : [optional]
                | **include** (list<SupplyInventoryType>) : [required] Enum [ AUDIO, DISPLAY, VIDEO ] 1..3 items

        Returns
            ApiResponse (200)

            | **advertisingDeals** (list<AdvertisingDeal>) : [optional] 0..10000 items
                | **adProduct** (AdProduct) : [required] Enum [ AMAZON_DSP ]
                | **advertisingDealId** (string) : [required] A unique identifier generated by ADSP for a deal. This is not the same as the identifier provided by an exchange/SSP for a deal.
                | **creationDateTime** (string) : [required] The date time that the deal was created. date-time
                | **creativeRequirements** (CreativeRequirements) : [optional] Creative requirements associated with the deal.
                    | **creativeSource** (CreativeSource) : [optional] Enum [ ADVERTISER, PUBLISHER ]
                | **customPublisherDescription** (string) : [optional] Custom description of the publisher providing inventory for this deal.
                | **dealType** (AdvertisingDealType) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED ]
                | **endDateTime** (string) : [required] The end date time for the deal. date-time
                | **exchangeDealId** (string) : [optional] An identifier provided by an exchange/SSP for a deal. This is the deal ID visible in the ADSP UI and used by exchanges/SSPs when communicating with advertisers.
                | **exchangeId** (string) : [optional] The exchange/SSP that provides the deal.
                | **name** (string) : [required] The name of the deal.
                | **startDateTime** (string) : [required] The start date time for the deal. date-time
                | **status** (AdvertisingDealStatus) : [required]
                    | **status** (AdvertisingDealStatusEnum) : [required] Enum [ ACTIVE, ENDED, PAUSED, SCHEDULED ]
                | **supplyInventoryTypes** (list<SupplyInventoryType>) : [optional] The inventory type of the deal declared by the supplier. Use this field to find deals compatible with an ad group. For a DISPLAY ad group, query deals with supplyInventoryType DISPLAY. For a STREAMING_TV or ONLINE_VID... Enum [ AUDIO, DISPLAY, VIDEO ] 0..3 items
                | **supplyMetadata** (SupplyMetadata) : [optional] Supply-specific metadata for a deal. Which metadata applies depends on the type of supply the deal provides — for example, live-sports deals carry live-events classification (sports, leagues, broadcasters).
                | **terms** (AdvertisingDealTerms) : [optional] Terms for a deal. Supports PA & PD deals along with both spend-based guarantees (standard PG) and share-of-voice based guarantees (PG-SOV).
                    | **budget** (MonetaryBudget) : [optional]
                    | **guaranteed** (bool) : [required] If true, deal is PG Deal.
                    | **marketplaceDeal** (bool) : [required] If true, deal is available to all Amazon DSP entities globally. Marketplace deals cannot be edited by individual buyers.
                    | **price** (AdvertisingDealPrice) : [required]
                    | **shareOfVoicePercentage** (float) : [optional] Guaranteed Share-of-voice Percentage of the advertising deal. Used for SOV-based PG deals. Value must be > 0 and <= 100. Mutually exclusive with budget. double
            | **nextToken** (string) : [optional]
            | **totalResults** (int) : [optional] int32

        Headers
            | **Amazon-Ads-AccountId** (string) : [required] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            inventory_edit, inventory_view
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

        Create advertising deals

        Request Body [Required]
            | **advertisingDeals** (list<AdvertisingDealCreate>) : [required] 1..10 items
                | **adProduct** (AdProduct) : [required] Enum [ AMAZON_DSP ]
                | **customPublisherDescription** (string) : [optional] Custom description of the publisher providing inventory for this deal.
                | **dealType** (AdvertisingDealType) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED ]
                | **endDateTime** (string) : [required] The end date time for the deal. date-time
                | **exchangeDealId** (string) : [optional] An identifier provided by an exchange/SSP for a deal. This is the deal ID visible in the ADSP UI and used by exchanges/SSPs when communicating with advertisers.
                | **exchangeId** (string) : [optional] The exchange/SSP that provides the deal.
                | **name** (string) : [required] The name of the deal.
                | **startDateTime** (string) : [required] The start date time for the deal. date-time
                | **terms** (CreateAdvertisingDealTerms) : [optional] Terms for a deal. Supports PA & PD deals along with both spend-based guarantees (standard PG) and share-of-voice based guarantees (PG-SOV).
                    | **budget** (CreateMonetaryBudget) : [optional]
                        | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, CNY, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, PLN, SAR, SEK, SGD, TRY, USD ]
                        | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved... double
                    | **price** (CreateAdvertisingDealPrice) : [required]
                        | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, CNY, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, PLN, SAR, SEK, SGD, TRY, USD ]
                        | **priceType** (AdvertisingDealPriceType) : [required] Enum [ FIXED_CPM, FIXED_PRICE, FLOOR_RATE ]
                        | **value** (float) : [required] The monetary amount of the price in the given currency. double

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
            | **success** (list<AdvertisingDealMultiStatusSuccess>) : [optional] 0..10 items
                | **advertisingDeal** (AdvertisingDeal) : [required]
                    | **adProduct** (AdProduct) : [required] Enum [ AMAZON_DSP ]
                    | **advertisingDealId** (string) : [required] A unique identifier generated by ADSP for a deal. This is not the same as the identifier provided by an exchange/SSP for a deal.
                    | **creationDateTime** (string) : [required] The date time that the deal was created. date-time
                    | **creativeRequirements** (CreativeRequirements) : [optional] Creative requirements associated with the deal.
                    | **customPublisherDescription** (string) : [optional] Custom description of the publisher providing inventory for this deal.
                    | **dealType** (AdvertisingDealType) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED ]
                    | **endDateTime** (string) : [required] The end date time for the deal. date-time
                    | **exchangeDealId** (string) : [optional] An identifier provided by an exchange/SSP for a deal. This is the deal ID visible in the ADSP UI and used by exchanges/SSPs when communicating with advertisers.
                    | **exchangeId** (string) : [optional] The exchange/SSP that provides the deal.
                    | **name** (string) : [required] The name of the deal.
                    | **startDateTime** (string) : [required] The start date time for the deal. date-time
                    | **status** (AdvertisingDealStatus) : [required]
                    | **supplyInventoryTypes** (list<SupplyInventoryType>) : [optional] The inventory type of the deal declared by the supplier. Use this field to find deals compatible with an ad group. For a DISPLAY ad group, query deals with supplyInventoryType DISPLAY. For a STREAMING_TV or ONLINE_VID... Enum [ AUDIO, DISPLAY, VIDEO ] 0..3 items
                    | **supplyMetadata** (SupplyMetadata) : [optional] Supply-specific metadata for a deal. Which metadata applies depends on the type of supply the deal provides — for example, live-sports deals carry live-events classification (sports, leagues, broadcasters).
                    | **terms** (AdvertisingDealTerms) : [optional] Terms for a deal. Supports PA & PD deals along with both spend-based guarantees (standard PG) and share-of-voice based guarantees (PG-SOV).
                | **index** (int) : [required] range 0..9; int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [required] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            inventory_edit, inventory_view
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

        Update advertising deals

        Request Body [Required]
            | **advertisingDeals** (list<AdvertisingDealUpdate>) : [required] 1..10 items
                | **advertisingDealId** (string) : [required] A unique identifier generated by ADSP for a deal. This is not the same as the identifier provided by an exchange/SSP for a deal.
                | **customPublisherDescription** (string) : [optional] Custom description of the publisher providing inventory for this deal.
                | **dealType** (AdvertisingDealType) : [optional] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED ]
                | **endDateTime** (string) : [optional] The end date time for the deal. date-time
                | **name** (string) : [optional] The name of the deal.
                | **startDateTime** (string) : [optional] The start date time for the deal. date-time
                | **terms** (UpdateAdvertisingDealTerms) : [optional] Terms for a deal. Supports PA & PD deals along with both spend-based guarantees (standard PG) and share-of-voice based guarantees (PG-SOV).
                    | **budget** (UpdateMonetaryBudget) : [optional]
                        | **currencyCode** (CurrencyCode) : [optional] Enum [ AED, AUD, BRL, CAD, CHF, CNY, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, PLN, SAR, SEK, SGD, TRY, USD ]
                        | **value** (float) : [optional] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved... double
                    | **price** (UpdateAdvertisingDealPrice) : [optional]
                        | **currencyCode** (CurrencyCode) : [optional] Enum [ AED, AUD, BRL, CAD, CHF, CNY, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, PLN, SAR, SEK, SGD, TRY, USD ]
                        | **priceType** (AdvertisingDealPriceType) : [optional] Enum [ FIXED_CPM, FIXED_PRICE, FLOOR_RATE ]
                        | **value** (float) : [optional] The monetary amount of the price in the given currency. double

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
            | **success** (list<AdvertisingDealMultiStatusSuccess>) : [optional] 0..10 items
                | **advertisingDeal** (AdvertisingDeal) : [required]
                    | **adProduct** (AdProduct) : [required] Enum [ AMAZON_DSP ]
                    | **advertisingDealId** (string) : [required] A unique identifier generated by ADSP for a deal. This is not the same as the identifier provided by an exchange/SSP for a deal.
                    | **creationDateTime** (string) : [required] The date time that the deal was created. date-time
                    | **creativeRequirements** (CreativeRequirements) : [optional] Creative requirements associated with the deal.
                    | **customPublisherDescription** (string) : [optional] Custom description of the publisher providing inventory for this deal.
                    | **dealType** (AdvertisingDealType) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED ]
                    | **endDateTime** (string) : [required] The end date time for the deal. date-time
                    | **exchangeDealId** (string) : [optional] An identifier provided by an exchange/SSP for a deal. This is the deal ID visible in the ADSP UI and used by exchanges/SSPs when communicating with advertisers.
                    | **exchangeId** (string) : [optional] The exchange/SSP that provides the deal.
                    | **name** (string) : [required] The name of the deal.
                    | **startDateTime** (string) : [required] The start date time for the deal. date-time
                    | **status** (AdvertisingDealStatus) : [required]
                    | **supplyInventoryTypes** (list<SupplyInventoryType>) : [optional] The inventory type of the deal declared by the supplier. Use this field to find deals compatible with an ad group. For a DISPLAY ad group, query deals with supplyInventoryType DISPLAY. For a STREAMING_TV or ONLINE_VID... Enum [ AUDIO, DISPLAY, VIDEO ] 0..3 items
                    | **supplyMetadata** (SupplyMetadata) : [optional] Supply-specific metadata for a deal. Which metadata applies depends on the type of supply the deal provides — for example, live-sports deals carry live-events classification (sports, leagues, broadcasters).
                    | **terms** (AdvertisingDealTerms) : [optional] Terms for a deal. Supports PA & PD deals along with both spend-based guarantees (standard PG) and share-of-voice based guarantees (PG-SOV).
                | **index** (int) : [required] range 0..9; int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [required] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            inventory_edit, inventory_view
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

        Query advertisingDeal

        Request Body [Optional]
            | **advertisingDealIdFilter** (SBAdvertisingDealAdvertisingDealIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..10 items
            | **maxResults** (int) : [optional] default 10; range 1..50; int32
            | **nameFilter** (SBAdvertisingDealNameFilter) : [optional]
                | **include** (list<string>) : [required] 1..10 items
                | **queryTermMatchType** (SBAdvertisingDealNameFilterType) : [required] Enum [ BROAD_MATCH, EXACT_MATCH ]
            | **nextToken** (string) : [optional]

        Returns
            ApiResponse (200)

            | **advertisingDeals** (list<SBAdvertisingDeal>) : [optional] 0..50 items
                | **advertisingDealId** (string) : [required] A unique identifier for a deal.
                | **endDateTime** (string) : [required] The end date time for the deal. date-time
                | **name** (string) : [required] The name of the deal.
                | **price** (SBAdvertisingDealPrice) : [optional]
                    | **currencyCode** (SBCurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, CNY, DKK, EGP, EUR, GBP, INR, JPY, MXN, MXP, NGN, NOK, NZD, PLN, SAR, SEK, SGD, TRY, USD, ZAR ]
                    | **priceType** (SBAdvertisingDealPriceType) : [required] Enum [ FIXED_PRICE ]
                    | **value** (float) : [required] The monetary amount of the price in the given currency. double
                | **replacingDealId** (string) : [optional] The ID of an advertising deal that this deal intends to replace.
                | **startDateTime** (string) : [required] The start date time for the deal. date-time
                | **state** (SBAdvertisingDealState) : [optional] Enum [ DRAFT, PROPOSED ]
                | **status** (SBAdvertisingDealStatus) : [required]
                    | **status** (SBAdvertisingDealStatusEnum) : [required] Enum [ DRAFT, MODERATION_APPROVED, PROPOSED ]
            | **nextToken** (string) : [optional]

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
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

    @sp_endpoint('/adsApi/v1/create/advertisingDeals/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_sb_advertising_deals(self, **kwargs) -> ApiResponse:
        r"""
        create_sb_advertising_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create SB AdvertisingDeals (operationId: SBCreateAdvertisingDeal)

        Create advertisingDeal

        Request Body [Required]
            | **advertisingDeals** (list<SBAdvertisingDealCreate>) : [optional] 1..10 items
                | **endDateTime** (string) : [required] The end date time for the deal. date-time
                | **name** (string) : [required] The name of the deal.
                | **price** (SBCreateAdvertisingDealPrice) : [optional]
                    | **priceType** (SBAdvertisingDealPriceType) : [required] Enum [ FIXED_PRICE ]
                    | **value** (float) : [required] The monetary amount of the price in the given currency. double
                | **replacingDealId** (string) : [optional] The ID of an advertising deal that this deal intends to replace.
                | **startDateTime** (string) : [required] The start date time for the deal. date-time
                | **state** (SBAdvertisingDealState) : [optional] Enum [ DRAFT, PROPOSED ]

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
            | **success** (list<SBAdvertisingDealMultiStatusSuccess>) : [optional] 0..10 items
                | **advertisingDeal** (SBAdvertisingDeal) : [required]
                    | **advertisingDealId** (string) : [required] A unique identifier for a deal.
                    | **endDateTime** (string) : [required] The end date time for the deal. date-time
                    | **name** (string) : [required] The name of the deal.
                    | **price** (SBAdvertisingDealPrice) : [optional]
                    | **replacingDealId** (string) : [optional] The ID of an advertising deal that this deal intends to replace.
                    | **startDateTime** (string) : [required] The start date time for the deal. date-time
                    | **state** (SBAdvertisingDealState) : [optional] Enum [ DRAFT, PROPOSED ]
                    | **status** (SBAdvertisingDealStatus) : [required]
                | **index** (int) : [required] range 0..9; int32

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

    @sp_endpoint('/adsApi/v1/update/advertisingDeals/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def update_sb_advertising_deals(self, **kwargs) -> ApiResponse:
        r"""
        update_sb_advertising_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Update SB AdvertisingDeals (operationId: SBUpdateAdvertisingDeal)

        Update advertisingDeal

        Request Body [Required]
            | **advertisingDeals** (list<SBAdvertisingDealUpdate>) : [optional] 1..10 items
                | **advertisingDealId** (string) : [required] A unique identifier for a deal.
                | **endDateTime** (string) : [optional] The end date time for the deal. date-time
                | **name** (string) : [optional] The name of the deal.
                | **price** (SBUpdateAdvertisingDealPrice) : [optional]
                    | **priceType** (SBAdvertisingDealPriceType) : [optional] Enum [ FIXED_PRICE ]
                    | **value** (float) : [optional] The monetary amount of the price in the given currency. double
                | **replacingDealId** (string) : [optional] The ID of an advertising deal that this deal intends to replace. nullable
                | **startDateTime** (string) : [optional] The start date time for the deal. date-time
                | **state** (SBAdvertisingDealState) : [optional] Enum [ DRAFT, PROPOSED ]

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
            | **success** (list<SBAdvertisingDealMultiStatusSuccess>) : [optional] 0..10 items
                | **advertisingDeal** (SBAdvertisingDeal) : [required]
                    | **advertisingDealId** (string) : [required] A unique identifier for a deal.
                    | **endDateTime** (string) : [required] The end date time for the deal. date-time
                    | **name** (string) : [required] The name of the deal.
                    | **price** (SBAdvertisingDealPrice) : [optional]
                    | **replacingDealId** (string) : [optional] The ID of an advertising deal that this deal intends to replace.
                    | **startDateTime** (string) : [required] The start date time for the deal. date-time
                    | **state** (SBAdvertisingDealState) : [optional] Enum [ DRAFT, PROPOSED ]
                    | **status** (SBAdvertisingDealStatus) : [required]
                | **index** (int) : [required] range 0..9; int32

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

    @sp_endpoint('/adsApi/v1/delete/advertisingDeals/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def delete_sb_advertising_deals(self, **kwargs) -> ApiResponse:
        r"""
        delete_sb_advertising_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Delete SB AdvertisingDeals (operationId: SBDeleteAdvertisingDeal)

        Delete advertisingDeal

        Request Body [Required]
            | **advertisingDealIds** (list<string>) : [optional] 1..10 items

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
            | **success** (list<SBAdvertisingDealMultiStatusSuccess>) : [optional] 0..10 items
                | **advertisingDeal** (SBAdvertisingDeal) : [required]
                    | **advertisingDealId** (string) : [required] A unique identifier for a deal.
                    | **endDateTime** (string) : [required] The end date time for the deal. date-time
                    | **name** (string) : [required] The name of the deal.
                    | **price** (SBAdvertisingDealPrice) : [optional]
                    | **replacingDealId** (string) : [optional] The ID of an advertising deal that this deal intends to replace.
                    | **startDateTime** (string) : [required] The start date time for the deal. date-time
                    | **state** (SBAdvertisingDealState) : [optional] Enum [ DRAFT, PROPOSED ]
                    | **status** (SBAdvertisingDealStatus) : [required]
                | **index** (int) : [required] range 0..9; int32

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
