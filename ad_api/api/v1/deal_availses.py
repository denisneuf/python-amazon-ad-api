from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class DealAvailses(Client):
    r"""
    DealAvailses(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified DealAvailses endpoints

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
    @sp_endpoint('/adsApi/v1/query/dealAvailses', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def query_deal_availses(self, **kwargs) -> ApiResponse:
        r"""
        query_deal_availses(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query Deal Availses (operationId: QueryDealAvails)

        Query deal avails by advertising deal ID. Returns avails records aggregated by selected attributes over the last 7 days, sorted by eligible avails descending.

        Request Body [Required]
            | **adProductFilter** (DealAvailsAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] 1..1 items
            | **advertisingDealIdFilter** (DealAvailsAdvertisingDealIdFilter) : [required]
                | **include** (list<string>) : [required] 1..1000 items
            | **eligibleAvailsTargetingFilter** (DealAvailsEligibleAvailsTargetingFilter) : [optional]
                | **include** (list<EligibleAvailsTargeting>) : [required] 1..1 items
                    | **appListTargetingEntries** (list<AppListTargetingEntry>) : [optional] App list targeting entries. App, domain, app list, and domain list targeting entries are always combined with OR logic because a bid contains either an app or a domain, never both. 0..1000 items
                        | **appListId** (string) : [required] The app list to target.
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **appTargetingEntries** (list<AppTargetingEntry>) : [optional] App targeting entries. App, domain, app list, and domain list targeting entries are always combined with OR logic because a bid contains either an app or a domain, never both. 0..1000 items
                        | **appId** (string) : [required] The app to target.
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **audienceTargetingEntries** (list<AudienceTargetingEntry>) : [optional] Audience targeting entries. Entries are grouped by groupId. Within a group, audiences are OR'd (union). Across included groups, groups are AND'd (intersection). 0..1000 items
                        | **audienceId** (string) : [required] The audience segment to target.
                        | **groupId** (string) : [required] Identifies the group this audience belongs to. Audiences sharing the same groupId are OR'd together. Use any unique string per group (e.g. '1', '2').
                        | **negative** (bool) : [optional] When true, this audience belongs to a negative (exclusion) group. Defaults to false when omitted.
                    | **creativeSizeTargetingEntries** (list<CreativeSizeTargetingEntry>) : [optional] Creative size targeting entries. 0..1000 items
                        | **creativeSize** (Size) : [required]
                            | **height** (int) : [required] The height of the creative placement. int32
                            | **width** (int) : [required] The width of the creative placement. int32
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **deviceTypeTargetingEntries** (list<DeviceTypeTargetingEntry>) : [optional] Device type targeting entries. 0..1000 items
                        | **deviceType** (DeviceType) : [required] Enum [ CONNECTED_DEVICE, CONNECTED_TV, DESKTOP, MOBILE, UNKNOWN ]
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **domainListTargetingEntries** (list<DomainListTargetingEntry>) : [optional] Domain list targeting entries. App, domain, app list, and domain list targeting entries are always combined with OR logic because a bid contains either an app or a domain, never both. 0..1000 items
                        | **domainListId** (string) : [required] The domain list to target.
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **domainTargetingEntries** (list<DomainTargetingEntry>) : [optional] Domain targeting entries. App, domain, app list, and domain list targeting entries are always combined with OR logic because a bid contains either an app or a domain, never both. 0..1000 items
                        | **domainEntry** (DomainEntry) : [required] A single domain entry in a domain list.
                            | **domainName** (string) : [required] The domain name (e.g., example.com).
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **inventoryTypeTargetingEntries** (list<InventoryTypeTargetingEntry>) : [optional] Inventory type targeting entries. 0..1000 items
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **inventoryType** (InventoryType) : [required] Enum [ AUDIO, DISPLAY, ONLINE_VIDEO, STREAMING_TV, VIDEO ]
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **locationTargetingEntries** (list<LocationTargetingEntry>) : [optional] Location targeting entries. 0..1000 items
                        | **countryCode** (CountryCode) : [required] Enum [ AE, AT, AU, BE, BH, BR, CA, CH, CN, DE, DK, ES, FI, FR, GB, IE, IL, IN, IT, JP, KW, LU, MA, MX, NL, NO, NZ, OTHER, OTHER_EEA, SA, SE, TR, US, ZZ ]
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **supplierSellerTargetingEntries** (list<SupplierSellerTargetingEntry>) : [optional] Supplier seller targeting entries. 0..1000 items
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                        | **supplierSellerId** (string) : [required] The supplier seller to target.
            | **groupByAttributesFilter** (DealAvailsDealAvailsAttributeFieldFilter) : [optional]
                | **include** (list<DealAvailsAttributeField>) : [required] 1..8 items
            | **maxResults** (int) : [optional] default 100 range 1..1000 int32
            | **nextToken** (string) : [optional]
            | **sort** (list<DealAvailsSortOption>) : [optional] 0..2 items
                | **by** (DealAvailsSortOptionsFields) : [required] Enum [ eligibleAvails, totalAvails ]
                | **direction** (SortDirection) : [optional] Enum [ ASCENDING, DESCENDING ]

        Returns
            ApiResponse (200)

            | **dealAvailses** (list<DealAvails>) : [optional] 0..1000 items
                | **adProduct** (AdProduct) : [required] Enum [ AMAZON_DSP ]
                | **advertisingDealId** (string) : [required] The advertising deal this avails record belongs to.
                | **appId** (string) : [optional] App for this avails slice.
                | **audienceId** (string) : [optional] Audience segment for this avails slice.
                | **countryCode** (CountryCode) : [optional] Enum [ AE, AT, AU, BE, BH, BR, CA, CH, CN, DE, DK, ES, FI, FR, GB, IE, IL, IN, IT, JP, KW, LU, MA, MX, NL, NO, NZ, OTHER, OTHER_EEA, SA, SE, TR, US, ZZ ]
                | **creativeSize** (Size) : [optional]
                    | **height** (int) : [required] The height of the creative placement. int32
                    | **width** (int) : [required] The width of the creative placement. int32
                | **dealAvailsId** (string) : [required] A unique identifier for the deal avails record.
                | **deviceType** (DeviceType) : [optional] Enum [ CONNECTED_DEVICE, CONNECTED_TV, DESKTOP, MOBILE, UNKNOWN ]
                | **domainEntry** (DomainEntry) : [optional] A single domain entry in a domain list.
                    | **domainName** (string) : [required] The domain name (e.g., example.com).
                | **eligibleAvails** (int) : [required] Bid opportunities over the last 7 days eligible for bidding (bids and no-bids, excluding punts). Filtered by the EligibleAvailsTargeting when provided. range 0..9223372036854776000 int64
                | **eligibleAvailsTargeting** (EligibleAvailsTargeting) : [optional] Targeting that filters eligible avails. All targeting dimensions are AND'd together, except app and domain entries (including list variants) which are OR'd together since a bid contains either an app or a domain, never both. Within a dimension, entries are composed via groupId (see individual entry descriptions). The combined total of entries across all targeting dimensions must not exceed 1000.
                    | **appListTargetingEntries** (list<AppListTargetingEntry>) : [optional] App list targeting entries. App, domain, app list, and domain list targeting entries are always combined with OR logic because a bid contains either an app or a domain, never both. 0..1000 items
                        | **appListId** (string) : [required] The app list to target.
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **appTargetingEntries** (list<AppTargetingEntry>) : [optional] App targeting entries. App, domain, app list, and domain list targeting entries are always combined with OR logic because a bid contains either an app or a domain, never both. 0..1000 items
                        | **appId** (string) : [required] The app to target.
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **audienceTargetingEntries** (list<AudienceTargetingEntry>) : [optional] Audience targeting entries. Entries are grouped by groupId. Within a group, audiences are OR'd (union). Across included groups, groups are AND'd (intersection). 0..1000 items
                        | **audienceId** (string) : [required] The audience segment to target.
                        | **groupId** (string) : [required] Identifies the group this audience belongs to. Audiences sharing the same groupId are OR'd together. Use any unique string per group (e.g. '1', '2').
                        | **negative** (bool) : [optional] When true, this audience belongs to a negative (exclusion) group. Defaults to false when omitted.
                    | **creativeSizeTargetingEntries** (list<CreativeSizeTargetingEntry>) : [optional] Creative size targeting entries. 0..1000 items
                        | **creativeSize** (Size) : [required]
                            | **height** (int) : [required] The height of the creative placement. int32
                            | **width** (int) : [required] The width of the creative placement. int32
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **deviceTypeTargetingEntries** (list<DeviceTypeTargetingEntry>) : [optional] Device type targeting entries. 0..1000 items
                        | **deviceType** (DeviceType) : [required] Enum [ CONNECTED_DEVICE, CONNECTED_TV, DESKTOP, MOBILE, UNKNOWN ]
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **domainListTargetingEntries** (list<DomainListTargetingEntry>) : [optional] Domain list targeting entries. App, domain, app list, and domain list targeting entries are always combined with OR logic because a bid contains either an app or a domain, never both. 0..1000 items
                        | **domainListId** (string) : [required] The domain list to target.
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **domainTargetingEntries** (list<DomainTargetingEntry>) : [optional] Domain targeting entries. App, domain, app list, and domain list targeting entries are always combined with OR logic because a bid contains either an app or a domain, never both. 0..1000 items
                        | **domainEntry** (DomainEntry) : [required] A single domain entry in a domain list.
                            | **domainName** (string) : [required] The domain name (e.g., example.com).
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **inventoryTypeTargetingEntries** (list<InventoryTypeTargetingEntry>) : [optional] Inventory type targeting entries. 0..1000 items
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **inventoryType** (InventoryType) : [required] Enum [ AUDIO, DISPLAY, ONLINE_VIDEO, STREAMING_TV, VIDEO ]
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **locationTargetingEntries** (list<LocationTargetingEntry>) : [optional] Location targeting entries. 0..1000 items
                        | **countryCode** (CountryCode) : [required] Enum [ AE, AT, AU, BE, BH, BR, CA, CH, CN, DE, DK, ES, FI, FR, GB, IE, IL, IN, IT, JP, KW, LU, MA, MX, NL, NO, NZ, OTHER, OTHER_EEA, SA, SE, TR, US, ZZ ]
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                    | **supplierSellerTargetingEntries** (list<SupplierSellerTargetingEntry>) : [optional] Supplier seller targeting entries. 0..1000 items
                        | **groupId** (string) : [required] Identifies the group this entry belongs to. Entries sharing the same groupId are OR'd together.
                        | **negative** (bool) : [optional] When true, this entry is a negative (exclusion) target. Defaults to false when omitted.
                        | **supplierSellerId** (string) : [required] The supplier seller to target.
                | **groupByAttributes** (list<DealAvailsAttributeField>) : [optional] Attributes to break results down by. When empty or omitted, results are aggregated to one entry per deal. APP, DOMAIN, SUPPLIER_SELLER, and CREATIVE_SIZE are high-cardinality attributes. At most one high-cardinality attribute may be requested, unless every requested high-cardinality attribute is one of APP, DOMAIN, or SUPPLIER_SELLER, which may be combined with each other. A request that groups by any high-cardinality attribute is limited to a single advertisingDealId. 0..10 items
                | **inventoryType** (InventoryType) : [optional] Enum [ AUDIO, DISPLAY, ONLINE_VIDEO, STREAMING_TV, VIDEO ]
                | **supplierSellerId** (string) : [optional] The supplier seller associated with this avails record.
                | **totalAvails** (int) : [required] Total bid opportunities over the last 7 days for this deal, including bids, no-bids, and punts. Not filtered by the EligibleAvailsTargeting. range 0..9223372036854776000 int64
            | **nextToken** (string) : [optional]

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
