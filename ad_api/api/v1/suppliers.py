from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class Suppliers(Client):
    r"""
    Suppliers(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified Suppliers endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.

    The contract declares AccountId and the Manager variant
    Amazon-Ads-Manager-AccountId, both optional; marked with
    the canonical Manager header the client sends.
    """

    # Contract declares AccountId and the Manager variant
    # Amazon-Ads-Manager-AccountId; marked with the canonical
    # Manager header the client sends.
    @sp_endpoint('/adsApi/v1/query/suppliers', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def query_suppliers(self, **kwargs) -> ApiResponse:
        r"""
        query_suppliers(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query Suppliers (operationId: QuerySupplier)

        Query suppliers. A supplier is a business entity that sends advertising inventory to Amazon DSP, either through direct publisher relationships or as an intermediary such as a supply-side platform (SSP). Use this API to search suppliers by ID or name, or to find the suppliers that can serve a given inventory type or delivery channel in the open auction.

        Request Body [Required]
            | **adProductFilter** (SupplierAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] Enum [ AMAZON_DSP ] 1..1 items
            | **integrationTypeFilter** (SupplierIntegrationTypeFilter) : [optional]
                | **include** (list<IntegrationType>) : [required] Enum [ BIDSWITCH, DIRECT ] 1..2 items
            | **maxResults** (int) : [optional] default 10 range 1..100 int32
            | **nextToken** (string) : [optional]
            | **openAuctionDeliveryChannelsFilter** (SupplierDeliveryChannelFilter) : [optional]
                | **include** (list<DeliveryChannel>) : [required] Enum [ CTV-RTB, MobileApp-RTB, Web-RTB ] 1..3 items
            | **openAuctionDeviceTypesFilter** (SupplierDeviceTypeFilter) : [optional]
                | **include** (list<DeviceType>) : [required] Enum [ CONNECTED_DEVICE, CONNECTED_TV, DESKTOP, MOBILE ] 1..4 items
            | **openAuctionInventoryTypesFilter** (SupplierInventoryTypeFilter) : [optional]
                | **include** (list<InventoryType>) : [required] Enum [ AAP_MOBILE_APP, ALEXA_DEVICES, ALL, AMAZON_MOBILE_DISPLAY, AUDIO, AUDIO_AMAZON_DEAL, DIGITAL_OUT_OF_HOME, DISPLAY, LIVE_EVENTS, MOBILE_DISPLAY, NATIVE, ONLINE_VIDEO, PODCAST, STANDARD_DISPLAY, STREAMING_TV, STREAMING_TV_AMAZON_DEAL, VIDEO ] 1..17 items
            | **sort** (list<SupplierSortOption>) : [optional] 0..1 items
                | **by** (SupplierSortOptionsFields) : [required] Specify which field to order by. supplierName: ASCENDING,DESCENDING. Enum [ supplierName ]
                | **direction** (SortDirection) : [optional] Enum [ ASCENDING, DESCENDING ]
            | **stateFilter** (SupplierSupplierStateFilter) : [optional]
                | **include** (list<SupplierState>) : [required] Enum [ ACTIVE, CREATED, INACTIVE, TESTING ] 1..4 items
            | **supplierIdFilter** (SupplierSupplierIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..100 items
            | **supplierNameFilter** (SupplierSupplierNameFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items
                | **queryTermMatchType** (SupplierSupplierNameFilterType) : [required] Enum [ BROAD_MATCH ]
            | **typeFilter** (SupplierSupplierTypeFilter) : [required]
                | **include** (list<SupplierType>) : [required] Enum [ AMAZON_OWNED_AND_OPERATED, AMAZON_PUBLISHER_DIRECT, THIRD_PARTY_EXCHANGE ] 1..3 items

        Returns
            ApiResponse (200)

            | **nextToken** (string) : [optional]
            | **suppliers** (list<Supplier>) : [optional] 0..100 items
                | **adProduct** (AdProduct) : [required] Enum [ AMAZON_DSP ]
                | **canonicalId** (string) : [optional] The identifier advertisers use to target this supplier.
                | **countries** (list<CountryCode>) : [optional] Deprecated. Use ``eligibilityByInventoryType``. ISO 3166-1 alpha-2 country codes where supplier operates. Enum [ AE, AU, BE, BR, CA, CL, CO, DE, EG, ES, FR, GB, IE, IN, IT, JP, MX, NG, NL, NZ, PL, SA, SE, SG, TR, US, ZA ] 0..49 items
                | **domain** (string) : [optional] Corporate SCO domain in sellers.json supply chain object (e.g., pubmatic.com).
                | **eligibilityByInventoryType** (list<SupplierInventoryTypeEligibility>) : [optional] Where and on which device types this supplier's inventory types can be targeted. Each entry covers one or more inventory types that share the same countries and device types. An inventory type appears in at most one entry; an inventory type with no entry cannot be targeted. 0..17 items
                    | **allCountries** (bool) : [required] Whether these inventory types can be targeted in every country. When true, countries is empty.
                    | **allDeviceTypes** (bool) : [required] Whether these inventory types can be targeted without a device type restriction. When true, deviceTypes is empty.
                    | **countries** (list<CountryCode>) : [optional] ISO 3166-1 alpha-2 country codes where these inventory types can be targeted. Empty when allCountries is true. Enum [ AE, AU, BE, BR, CA, CL, CO, DE, EG, ES, FR, GB, IE, IN, IT, JP, MX, NG, NL, NZ, PL, SA, SE, SG, TR, US, ZA ] 0..49 items
                    | **deviceTypes** (list<DeviceType>) : [optional] The device types these inventory types can be targeted on. Empty when allDeviceTypes is true. Enum [ CONNECTED_DEVICE, CONNECTED_TV, DESKTOP, MOBILE ] 0..4 items
                    | **inventoryTypes** (list<InventoryType>) : [required] The inventory types this entry applies to. Enum [ AAP_MOBILE_APP, ALEXA_DEVICES, ALL, AMAZON_MOBILE_DISPLAY, AUDIO, AUDIO_AMAZON_DEAL, DIGITAL_OUT_OF_HOME, DISPLAY, LIVE_EVENTS, MOBILE_DISPLAY, NATIVE, ONLINE_VIDEO, PODCAST, STANDARD_DISPLAY, STREAMING_TV, STREAMING_TV_AMAZON_DEAL, VIDEO ] 1..17 items
                | **integrationType** (IntegrationType) : [optional] Enum [ BIDSWITCH, DIRECT ]
                | **owner** (string) : [optional] Parent owner company name of the Supplier. Defaults to brand name if unspecified.
                | **state** (SupplierState) : [optional] Enum [ ACTIVE, CREATED, INACTIVE, TESTING ]
                | **supplierId** (string) : [required] The unique identifier of the supplier (Long serialized as String).
                | **supplierName** (string) : [required] Canonical display name of the Supplier. Normalized across systems.
                | **supportedDeliveryChannels** (SupplierSupportedDeliveryChannels) : [optional] Which delivery channels a supplier can serve, grouped by how that inventory is bought. Each field covers one buying method, so a new method can be added later as its own field.
                    | **openAuctionDeliveryChannels** (list<DeliveryChannel>) : [optional] The delivery channels this supplier offers in the open auction. An EMPTY list means the supplier cannot be targeted in the open auction. Enum [ CTV-RTB, MobileApp-RTB, Web-RTB ] 0..3 items
                | **supportedDeviceTypes** (SupplierSupportedDeviceTypes) : [optional] Which classes of device a supplier can serve, grouped by how that inventory is bought.
                    | **openAuctionDeviceTypes** (list<DeviceType>) : [optional] The classes of device this supplier reaches in the open auction. An EMPTY list means the supplier cannot be targeted in the open auction. Enum [ CONNECTED_DEVICE, CONNECTED_TV, DESKTOP, MOBILE ] 0..4 items
                | **supportedInventoryTypes** (SupplierSupportedInventoryTypes) : [optional] What kinds of inventory a supplier can serve, grouped by how that inventory is bought. Each field covers one buying method, so a new method can be added later as its own field.
                    | **openAuctionInventoryTypes** (list<InventoryType>) : [optional] The kinds of inventory this supplier offers in the open auction. An EMPTY list means the supplier cannot be targeted in the open auction. Enum [ AAP_MOBILE_APP, ALEXA_DEVICES, ALL, AMAZON_MOBILE_DISPLAY, AUDIO, AUDIO_AMAZON_DEAL, DIGITAL_OUT_OF_HOME, DISPLAY, LIVE_EVENTS, MOBILE_DISPLAY, NATIVE, ONLINE_VIDEO, PODCAST, STANDARD_DISPLAY, STREAMING_TV, STREAMING_TV_AMAZON_DEAL, VIDEO ] 0..17 items
                | **type** (SupplierType) : [optional] The three supply categories an advertiser sees on the line item page. Enum [ AMAZON_OWNED_AND_OPERATED, AMAZON_PUBLISHER_DIRECT, THIRD_PARTY_EXCHANGE ]

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            inventory_view
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
