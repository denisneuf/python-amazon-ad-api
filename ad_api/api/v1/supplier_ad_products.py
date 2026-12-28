from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class SupplierAdProducts(Client):
    r"""
    SupplierAdProducts(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified SupplierAdProducts endpoints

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
    @sp_endpoint('/adsApi/v1/query/supplierAdProducts', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def query_supplier_ad_products(self, **kwargs) -> ApiResponse:
        r"""
        query_supplier_ad_products(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query SupplierAdProducts (operationId: QuerySupplierAdProduct)

        Query supplier ad products

        Request Body [Required]
            | **adProductFilter** (SupplierAdProductAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] Enum [ AMAZON_DSP ] 1..1 items
            | **countryFilter** (SupplierAdProductCountryCodeFilter) : [optional]
                | **include** (list<CountryCode>) : [required] Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 1..10 items
            | **dealTypeFilter** (SupplierAdProductAdvertisingDealTypeFilter) : [optional]
                | **include** (list<AdvertisingDealType>) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED, SHARE_OF_VOICE ] 1..10 items
            | **inventoryTypeFilter** (SupplierAdProductInventoryTypeFilter) : [optional]
                | **include** (list<InventoryType>) : [required] Enum [ AUDIO, DISPLAY, ONLINE_VIDEO, STANDARD_DISPLAY, STREAMING_TV, VIDEO ] 1..10 items
            | **maxDateTimeFilter** (SupplierAdProductMaxDateTimeFilter) : [optional]
                | **include** (list<string>) : [required] date-time 1..2 items
            | **maxResults** (int) : [optional] default 10 range 1..100 int32
            | **minDateTimeFilter** (SupplierAdProductMinDateTimeFilter) : [optional]
                | **include** (list<string>) : [required] date-time 1..2 items
            | **nameFilter** (SupplierAdProductSupplierNameFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items
            | **nextToken** (string) : [optional]
            | **sort** (list<SupplierAdProductSortOption>) : [optional] 0..2 items
                | **by** (SupplierAdProductSortOptionsFields) : [required] Specify which field to order by. name: ASCENDING,DESCENDING; supplierAdProductId: ASCENDING,DESCENDING. Enum [ name, supplierAdProductId ]
                | **direction** (SortDirection) : [optional] Enum [ ASCENDING, DESCENDING ]
            | **supplierAdProductIdFilter** (SupplierAdProductSupplierAdProductIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..50 items
            | **supplierProposalDestinationIdFilter** (SupplierAdProductSupplierProposalDestinationIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..10 items
            | **supplierPublisherIdFilter** (SupplierAdProductSupplierPublisherIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..10 items

        Returns
            ApiResponse (200)

            | **nextToken** (string) : [optional]
            | **supplierAdProducts** (list<SupplierAdProduct>) : [optional] 0..100 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **constraints** (SupplierAdProductConstraints) : [optional]
                    | **bookingConstraints** (SupplierAdProductBookingConstraints) : [optional] Booking constraints are the dates in which an advertiser can create a proposed deal. If an advertiser attempts to create a proposed deal outside of the booking constraint dates, an error will be returned by the supplier.
                        | **range** (SupplierBookingRangeConstraint) : [optional]
                            | **maxDateTime** (string) : [optional] Latest date that this product can be booked as a deal. date-time
                            | **minDateTime** (string) : [required] Earliest date that this product can be booked as a deal. date-time
                    | **budgetConstraints** (SupplierAdProductBudgetConstraints) : [optional]
                        | **maximumBudget** (MonetaryBudget) : [optional]
                            | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                            | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                            | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                        | **minimumBudget** (MonetaryBudget) : [optional]
                            | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                            | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                            | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                        | **privateAuctionBaseCpm** (MonetaryBudget) : [optional]
                            | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                            | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                            | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                        | **programGuaranteedBaseCpm** (MonetaryBudget) : [optional]
                            | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                            | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                            | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                    | **flightConstraints** (SupplierAdProductFlightConstraints) : [optional] Flight constraints limit the startDateTime and endDateTime on a proposed deal.
                        | **fixed** (SupplierFlightFixedConstraint) : [optional]
                            | **endDateTime** (string) : [required] Fixed end date for deals. date-time
                            | **startDateTime** (string) : [required] Fixed start date for deals. date-time
                        | **range** (SupplierFlightRangeConstraint) : [optional]
                            | **maxDateTime** (string) : [optional] Latest date that deals can execute. date-time
                            | **maxHours** (int) : [optional] Maximum number of hours a deal can run. int32
                            | **minDateTime** (string) : [required] Earliest date that deals can execute. date-time
                            | **minHours** (int) : [optional] Minimum number of hours a deal must run. int32
                    | **frequencyConstraints** (SupplierAdProductFrequencyConstraints) : [optional]
                        | **fixed** (SupplierFrequencyFixedConstraint) : [optional]
                            | **frequencyIntents** (list<Frequency>) : [optional] List of frequency intents applied to all deals. 0..49 items
                                | **eventCount** (int) : [optional] The number of events in a given frequency cap. range 1..500 int32
                                | **eventMaxCount** (int) : [required] The maximum number of times an EventType is served per user. For ADSP ad group, maximum supported value is 500. range 1..99000 int32
                                | **eventType** (EventType) : [optional] Enum [ IMPRESSION ]
                                | **extraFrequencyCapImpressionTypes** (list<ExtraFrequencyCapImpressionType>) : [optional] Add the additional types of impression to frequency cap. Default to empty list when not selected. Enum [ LinearTVImpression ] 0..10 items
                                | **frequencyTargetingSetting** (FrequencyTargetingSetting) : [required] Enum [ HOUSEHOLD, USER ]
                                | **timeCount** (int) : [optional] The value associated with the time and unit of time for this frequency cap. range 1..60 int32
                                | **timeUnit** (TimeUnit) : [optional] Enum [ DAYS, HOURS, MINUTES ]
                        | **range** (SupplierFrequencyRangeConstraint) : [optional]
                            | **maxCount** (int) : [optional] Maximum number of frequency intents allowed. int32
                            | **minCount** (int) : [optional] Minimum number of frequency intents allowed. int32
                        | **supportsFrequencyIntent** (bool) : [optional] Indicates whether publisher product supports frequency intents.
                    | **goalConstraints** (SupplierAdProductGoalConstraints) : [optional]
                        | **goalConstraintsExtension** (SupplierAdProductGoalConstraintsExtension) : [required]
                            | oneOf **amazonPublisherCloudGoalConstraints** (AmazonPublisherCloudGoalConstraints) : [required] Amazon Publisher Cloud specific goal constraints.
                                | **supportedGoals** (list<AmazonPublisherServicesGoalTypes>) : [optional] List of supported goal types for APC. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ] 0..49 items
                            | oneOf **amazonPublisherDirectGoalConstraints** (AmazonPublisherDirectGoalConstraints) : [required] Amazon Publisher Direct specific goal constraints.
                                | **supportedGoals** (list<AmazonPublisherServicesGoalTypes>) : [optional] List of supported goal types for APD. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ] 0..49 items
                    | **shareOfVoiceConstraints** (SupplierAdProductShareOfVoiceConstraints) : [optional]
                        | **fixed** (SupplierShareOfVoiceFixedConstraint) : [optional]
                            | **percent** (float) : [required] Fixed percentage of inventory elements. double
                        | **range** (SupplierShareOfVoiceRangeConstraint) : [optional]
                            | **maxPercent** (float) : [optional] Maximum percentage of inventory elements. double
                            | **minPercent** (float) : [optional] Minimum percentage of inventory elements. double
                            | **percentIncrement** (float) : [optional] Percentage increments for deals. double
                    | **targetingConstraints** (SupplierAdProductTargetingConstraints) : [optional] Targeting constraint values are limits on what may be targeted, such as minimum or maximum number of targeting that is available for a SupplierAdProduct.
                        | **fixed** (list<SupplierTargetGroup>) : [optional] Fixed targeting are target values that must be applied by the buyer for a proposed deal. If the targeting is not applied, then the deal may be rejected by the supplier. 0..49 items
                            | **groupDetails** (SupplierGroupDetails) : [optional]
                                | oneOf **supplierLocationGroup** (SupplierLocationGroup) : [required] Location group details for supplier.
                                    | **onlyUseRealTimeLocation** (bool) : [optional] Only use real-time location for this group. Targeting customers based on home location may deliver when they travel and their real-time location is outside the targeted locations. This can lead to discrepancies with internal or external reports that validate location based on the real-time location. This setting may not be available to select if the selected supplier ad product requires using a specific value.
                            | **groupName** (string) : [required]
                            | **groupTargets** (list<SupplierTarget>) : [required] 1..49 items
                                | **negative** (bool) : [optional] Indicates whether the target is negative or not. Negative targeting allows advertisers to provide intent where they do not want to show ads. Please ensure that the supplier for this target supports negative targeting before setting to true. If this field is not present, then negative is assumed to be false (meaning that a target is inclusive by default).
                                | **supplierTargetDetails** (SupplierTargetDetails) : [required]
                                    | oneOf **supplierAudienceTarget** (SupplierAudienceTarget) : [required] Target based on a specified audience ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audiences. Only numbers formatted as strings are accepted (e.g. '1'). To add audiences to a new group, choose any string not currently being used on this ad group. To add audiences to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience to target.
                                    | oneOf **supplierAudienceAgeTarget** (SupplierAudienceAgeTarget) : [required] Target based on a specified audience age ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audience ages. Only numbers formatted as strings are accepted (e.g. '1'). To add audience ages to a new group, choose any string not currently being used on this ad group. To add audience ages to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience age to target.
                                    | oneOf **supplierAudienceGenderTarget** (SupplierAudienceGenderTarget) : [required] Target based on a specified audience gender ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audience genders. Only numbers formatted as strings are accepted (e.g. '1'). To add audience genders to a new group, choose any string not currently being used on this ad group. To add audience genders to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience gender to target.
                                    | oneOf **supplierAudienceInterestsTarget** (SupplierAudienceInterestsTarget) : [required] Target based on a specified audience interest ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audience interests. Only numbers formatted as strings are accepted (e.g. '1'). To add audience interests to a new group, choose any string not currently being used on this ad group. To add audience interests to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience interest to target.
                                    | oneOf **supplierAudienceMoodTarget** (SupplierAudienceMoodTarget) : [required] Target based on a specified audience mood ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audience moods. Only numbers formatted as strings are accepted (e.g. '1'). To add audience moods to a new group, choose any string not currently being used on this ad group. To add audience moods to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience mood to target.
                                    | oneOf **supplierAudienceInMarketTarget** (SupplierAudienceInMarketTarget) : [required] Target based on a specified audience in-market ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audience in-market segments. Only numbers formatted as strings are accepted (e.g. '1'). To add audience in-market segments to a new group, choose any string not currently being used on this ad group. To add audience in-market segments to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience in-market segment to target.
                                    | oneOf **supplierAudienceHouseholdIncomeTarget** (SupplierAudienceHouseholdIncomeTarget) : [required] Target based on a specified audience household income ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audience household incomes. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household incomes to a new group, choose any string not currently being used on this ad group. To add audience household incomes to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience household income to target.
                                    | oneOf **supplierAudienceEducationTarget** (SupplierAudienceEducationTarget) : [required] Target based on a specified audience education ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audience educations. Only numbers formatted as strings are accepted (e.g. '1'). To add audience educations to a new group, choose any string not currently being used on this ad group. To add audience educations to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience education to target.
                                    | oneOf **supplierAudienceHomeownershipTarget** (SupplierAudienceHomeownershipTarget) : [required] Target based on a specified audience homeownership ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audience homeownerships. Only numbers formatted as strings are accepted (e.g. '1'). To add audience homeownerships to a new group, choose any string not currently being used on this ad group. To add audience homeownerships to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience homeownership to target.
                                    | oneOf **supplierAudienceHouseholdCompositionTarget** (SupplierAudienceHouseholdCompositionTarget) : [required] Target based on a specified audience household composition ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audience household compositions. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household compositions to a new group, choose any string not currently being used on this ad group. To add audience household compositions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience household composition to target.
                                    | oneOf **supplierAudienceMaritalStatusTarget** (SupplierAudienceMaritalStatusTarget) : [required] Target based on a specified audience marital status ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audience marital statuses. Only numbers formatted as strings are accepted (e.g. '1'). To add audience marital statuses to a new group, choose any string not currently being used on this ad group. To add audience marital statuses to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience marital status to target.
                                    | oneOf **supplierAudienceSocioeconomicGroupTarget** (SupplierAudienceSocioeconomicGroupTarget) : [required] Target based on a specified audience socioeconomic group ID.
                                        | **groupId** (string) : [optional] The string identifying a group of audience socioeconomic groups. Only numbers formatted as strings are accepted (e.g. '1'). To add audience socioeconomic groups to a new group, choose any string not currently being used on this ad group. To add audience socioeconomic groups to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The audience socioeconomic group to target.
                                    | oneOf **supplierLocationTarget** (SupplierLocationTarget) : [required] Location target for supplier. Multiple locations can be used.
                                        | **supplierTargetItemId** (string) : [required] The geo location values to target.
                                    | oneOf **supplierDayPartTarget** (SupplierDayPartTarget) : [required] Supplier target based on time of day.
                                        | **dayOfWeek** (DayOfWeek) : [required] Enum [ FRIDAY, MONDAY, SATURDAY, SUNDAY, THURSDAY, TUESDAY, WEDNESDAY ]
                                        | **timeOfDay** (TimeOfDay) : [required]
                                            | **endTime** (string) : [required] Selected end time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                            | **startTime** (string) : [required] Selected start time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                        | **timeZoneType** (SupplierTargetingDaypartTimezoneType) : [optional] Enum [ DEAL, VIEWER ]
                                    | oneOf **supplierDayPartDayTarget** (SupplierDayPartDayTarget) : [required] Target based on a specified daypart day ID.
                                        | **groupId** (string) : [optional] The string identifying a group of daypart days. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart days to a new group, choose any string not currently being used on this ad group. To add daypart days to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The daypart day to target.
                                    | oneOf **supplierDayPartTimeTarget** (SupplierDayPartTimeTarget) : [required] Target based on a specified daypart time ID.
                                        | **groupId** (string) : [optional] The string identifying a group of daypart times. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart times to a new group, choose any string not currently being used on this ad group. To add daypart times to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The daypart time to target.
                                    | oneOf **supplierContentCategoryTarget** (SupplierContentCategoryTarget) : [required] Target based on a specified content category ID.
                                        | **groupId** (string) : [optional] The string identifying a group of content categories. Only numbers formatted as strings are accepted (e.g. '1'). To add content categories to a new group, choose any string not currently being used on this ad group. To add content categories to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The content category to target.
                                    | oneOf **supplierContentGenreTarget** (SupplierContentGenreTarget) : [required] Target based on a specified content genre ID.
                                        | **groupId** (string) : [optional] The string identifying a group of content genres. Only numbers formatted as strings are accepted (e.g. '1'). To add content genres to a new group, choose any string not currently being used on this ad group. To add content genres to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The content genre to target.
                                    | oneOf **supplierContentRatingTarget** (SupplierContentRatingTarget) : [required] Target based on a specified content rating ID.
                                        | **groupId** (string) : [optional] The string identifying a group of content ratings. Only numbers formatted as strings are accepted (e.g. '1'). To add content ratings to a new group, choose any string not currently being used on this ad group. To add content ratings to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The content rating to target.
                                    | oneOf **supplierContentSensitiveCategoryTarget** (SupplierContentSensitiveCategoryTarget) : [required] Target based on a specified content sensitive category ID.
                                        | **groupId** (string) : [optional] The string identifying a group of content sensitive categories. Only numbers formatted as strings are accepted (e.g. '1'). To add content sensitive categories to a new group, choose any string not currently being used on this ad group. To add content sensitive categories to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The content sensitive category to target.
                                    | oneOf **supplierDeviceTypeTarget** (SupplierDeviceTypeTarget) : [required] Target based on a specified device type ID.
                                        | **groupId** (string) : [optional] The string identifying a group of device types. Only numbers formatted as strings are accepted (e.g. '1'). To add device types to a new group, choose any string not currently being used on this ad group. To add device types to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The device type to target.
                                    | oneOf **supplierDeviceOperatingSystemTarget** (SupplierDeviceOperatingSystemTarget) : [required] Target based on a specified device operating system ID.
                                        | **groupId** (string) : [optional] The string identifying a group of device operating systems. Only numbers formatted as strings are accepted (e.g. '1'). To add device operating systems to a new group, choose any string not currently being used on this ad group. To add device operating systems to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The device operating system to target.
                                    | oneOf **supplierPositionVideoTarget** (SupplierPositionVideoTarget) : [required] Target based on a specified video position ID.
                                        | **groupId** (string) : [optional] The string identifying a group of video positions. Only numbers formatted as strings are accepted (e.g. '1'). To add video positions to a new group, choose any string not currently being used on this ad group. To add video positions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The video position to target.
                                    | oneOf **supplierAppTarget** (SupplierAppTarget) : [required] Target based on a specified app ID.
                                        | **groupId** (string) : [optional] The string identifying a group of apps. Only numbers formatted as strings are accepted (e.g. '1'). To add apps to a new group, choose any string not currently being used on this ad group. To add apps to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                        | **supplierTargetItemId** (string) : [required] The app to target.
                                | **supplierTargetType** (SupplierTargetType) : [required] Enum [ APP, AUDIENCE, AUDIENCE_AGE, AUDIENCE_EDUCATION, AUDIENCE_GENDER, AUDIENCE_HOMEOWNERSHIP, AUDIENCE_HOUSEHOLD_COMPOSITION, AUDIENCE_HOUSEHOLD_INCOME, AUDIENCE_INTERESTS, AUDIENCE_IN_MARKET, AUDIENCE_MARITAL_STATUS, AUDIENCE_MOOD, AUDIENCE_SOCIOECONOMIC_GROUP, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_RATING, CONTENT_SENSITIVE_CATEGORY, DAYPART, DAYPART_DAY, DAYPART_TIME, DEVICE_OPERATING_SYSTEM, DEVICE_TYPE, LOCATION_CITY, LOCATION_COUNTRY, LOCATION_DESIGNATED_MARKET_AREA, LOCATION_METRO, LOCATION_POSTAL_CODE, LOCATION_REGION, POSITION_VIDEO ]
                            | **groupType** (SupplierGroupType) : [optional] Enum [ LOCATION ]
                        | **supplierTargetGroups** (list<SupplierTargetGroupConstraint>) : [optional] The supplier target groups that can be targeted and their constrained values. 0..49 items
                            | **groupConstraints** (list<SupplierTargetConstraint>) : [required] 1..49 items
                                | **negative** (SupplierTargetValueConstraint) : [optional]
                                    | **maxValues** (int) : [optional] Maximum number of supplier targets of a supplier target type for a proposed deal. If this value is not present, then the max is limited by the schema of SupplierProposedDeal. int32
                                    | **minValues** (int) : [optional] Minimum number of supplier targets of a supplier target type for a proposed deal. If this value is not present, then there is no minimum. int32
                                | **positive** (SupplierTargetValueConstraint) : [required]
                                    | **maxValues** (int) : [optional] Maximum number of supplier targets of a supplier target type for a proposed deal. If this value is not present, then the max is limited by the schema of SupplierProposedDeal. int32
                                    | **minValues** (int) : [optional] Minimum number of supplier targets of a supplier target type for a proposed deal. If this value is not present, then there is no minimum. int32
                                | **supplierTargetType** (SupplierTargetType) : [required] Enum [ APP, AUDIENCE, AUDIENCE_AGE, AUDIENCE_EDUCATION, AUDIENCE_GENDER, AUDIENCE_HOMEOWNERSHIP, AUDIENCE_HOUSEHOLD_COMPOSITION, AUDIENCE_HOUSEHOLD_INCOME, AUDIENCE_INTERESTS, AUDIENCE_IN_MARKET, AUDIENCE_MARITAL_STATUS, AUDIENCE_MOOD, AUDIENCE_SOCIOECONOMIC_GROUP, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_RATING, CONTENT_SENSITIVE_CATEGORY, DAYPART, DAYPART_DAY, DAYPART_TIME, DEVICE_OPERATING_SYSTEM, DEVICE_TYPE, LOCATION_CITY, LOCATION_COUNTRY, LOCATION_DESIGNATED_MARKET_AREA, LOCATION_METRO, LOCATION_POSTAL_CODE, LOCATION_REGION, POSITION_VIDEO ]
                            | **groupName** (string) : [required]
                            | **supplierTargetGroupConstraintDetails** (SupplierTargetGroupConstraintDetails) : [optional]
                                | oneOf **supplierTargetConstraintLocationDetails** (SupplierTargetConstraintLocationDetails) : [required]
                                    | **allowsRealTimeLocationOnly** (bool) : [required] Allows use of onlyUseRealTimeLocation in location targets for this supplier ad product. When enabled, targets customers based only on their real-time location rather than home location. Targeting based on home location may deliver when customers travel and their real-time location is outside the targeted locations, which can lead to discrepancies with reports that validate location based on real-time location.
                            | **supplierTargetGroupConstraintType** (SupplierTargetGroupConstraintType) : [optional] Enum [ LOCATION ]
                | **countryConfigurations** (list<CountryConfiguration>) : [optional] Supported countries for this supplier ad product. 0..49 items
                    | **constraintsOverride** (SupplierAdProductConstraints) : [optional]
                        | **bookingConstraints** (SupplierAdProductBookingConstraints) : [optional] Booking constraints are the dates in which an advertiser can create a proposed deal. If an advertiser attempts to create a proposed deal outside of the booking constraint dates, an error will be returned by the supplier.
                            | **range** (SupplierBookingRangeConstraint) : [optional]
                                | **maxDateTime** (string) : [optional] Latest date that this product can be booked as a deal. date-time
                                | **minDateTime** (string) : [required] Earliest date that this product can be booked as a deal. date-time
                        | **budgetConstraints** (SupplierAdProductBudgetConstraints) : [optional]
                            | **maximumBudget** (MonetaryBudget) : [optional]
                                | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                                | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                                | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                            | **minimumBudget** (MonetaryBudget) : [optional]
                                | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                                | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                                | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                            | **privateAuctionBaseCpm** (MonetaryBudget) : [optional]
                                | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                                | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                                | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                            | **programGuaranteedBaseCpm** (MonetaryBudget) : [optional]
                                | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                                | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                                | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                        | **flightConstraints** (SupplierAdProductFlightConstraints) : [optional] Flight constraints limit the startDateTime and endDateTime on a proposed deal.
                            | **fixed** (SupplierFlightFixedConstraint) : [optional]
                                | **endDateTime** (string) : [required] Fixed end date for deals. date-time
                                | **startDateTime** (string) : [required] Fixed start date for deals. date-time
                            | **range** (SupplierFlightRangeConstraint) : [optional]
                                | **maxDateTime** (string) : [optional] Latest date that deals can execute. date-time
                                | **maxHours** (int) : [optional] Maximum number of hours a deal can run. int32
                                | **minDateTime** (string) : [required] Earliest date that deals can execute. date-time
                                | **minHours** (int) : [optional] Minimum number of hours a deal must run. int32
                        | **frequencyConstraints** (SupplierAdProductFrequencyConstraints) : [optional]
                            | **fixed** (SupplierFrequencyFixedConstraint) : [optional]
                                | **frequencyIntents** (list<Frequency>) : [optional] List of frequency intents applied to all deals. 0..49 items
                                    | **eventCount** (int) : [optional] The number of events in a given frequency cap. range 1..500 int32
                                    | **eventMaxCount** (int) : [required] The maximum number of times an EventType is served per user. For ADSP ad group, maximum supported value is 500. range 1..99000 int32
                                    | **eventType** (EventType) : [optional] Enum [ IMPRESSION ]
                                    | **extraFrequencyCapImpressionTypes** (list<ExtraFrequencyCapImpressionType>) : [optional] Add the additional types of impression to frequency cap. Default to empty list when not selected. Enum [ LinearTVImpression ] 0..10 items
                                    | **frequencyTargetingSetting** (FrequencyTargetingSetting) : [required] Enum [ HOUSEHOLD, USER ]
                                    | **timeCount** (int) : [optional] The value associated with the time and unit of time for this frequency cap. range 1..60 int32
                                    | **timeUnit** (TimeUnit) : [optional] Enum [ DAYS, HOURS, MINUTES ]
                            | **range** (SupplierFrequencyRangeConstraint) : [optional]
                                | **maxCount** (int) : [optional] Maximum number of frequency intents allowed. int32
                                | **minCount** (int) : [optional] Minimum number of frequency intents allowed. int32
                            | **supportsFrequencyIntent** (bool) : [optional] Indicates whether publisher product supports frequency intents.
                        | **goalConstraints** (SupplierAdProductGoalConstraints) : [optional]
                            | **goalConstraintsExtension** (SupplierAdProductGoalConstraintsExtension) : [required]
                                | oneOf **amazonPublisherCloudGoalConstraints** (AmazonPublisherCloudGoalConstraints) : [required] Amazon Publisher Cloud specific goal constraints.
                                    | **supportedGoals** (list<AmazonPublisherServicesGoalTypes>) : [optional] List of supported goal types for APC. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ] 0..49 items
                                | oneOf **amazonPublisherDirectGoalConstraints** (AmazonPublisherDirectGoalConstraints) : [required] Amazon Publisher Direct specific goal constraints.
                                    | **supportedGoals** (list<AmazonPublisherServicesGoalTypes>) : [optional] List of supported goal types for APD. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ] 0..49 items
                        | **shareOfVoiceConstraints** (SupplierAdProductShareOfVoiceConstraints) : [optional]
                            | **fixed** (SupplierShareOfVoiceFixedConstraint) : [optional]
                                | **percent** (float) : [required] Fixed percentage of inventory elements. double
                            | **range** (SupplierShareOfVoiceRangeConstraint) : [optional]
                                | **maxPercent** (float) : [optional] Maximum percentage of inventory elements. double
                                | **minPercent** (float) : [optional] Minimum percentage of inventory elements. double
                                | **percentIncrement** (float) : [optional] Percentage increments for deals. double
                        | **targetingConstraints** (SupplierAdProductTargetingConstraints) : [optional] Targeting constraint values are limits on what may be targeted, such as minimum or maximum number of targeting that is available for a SupplierAdProduct.
                            | **fixed** (list<SupplierTargetGroup>) : [optional] Fixed targeting are target values that must be applied by the buyer for a proposed deal. If the targeting is not applied, then the deal may be rejected by the supplier. 0..49 items
                                | **groupDetails** (SupplierGroupDetails) : [optional]
                                    | oneOf **supplierLocationGroup** (SupplierLocationGroup) : [required] Location group details for supplier.
                                        | **onlyUseRealTimeLocation** (bool) : [optional] Only use real-time location for this group. Targeting customers based on home location may deliver when they travel and their real-time location is outside the targeted locations. This can lead to discrepancies with internal or external reports that validate location based on the real-time location. This setting may not be available to select if the selected supplier ad product requires using a specific value.
                                | **groupName** (string) : [required]
                                | **groupTargets** (list<SupplierTarget>) : [required] 1..49 items
                                    | **negative** (bool) : [optional] Indicates whether the target is negative or not. Negative targeting allows advertisers to provide intent where they do not want to show ads. Please ensure that the supplier for this target supports negative targeting before setting to true. If this field is not present, then negative is assumed to be false (meaning that a target is inclusive by default).
                                    | **supplierTargetDetails** (SupplierTargetDetails) : [required]
                                        | oneOf **supplierAudienceTarget** (SupplierAudienceTarget) : [required] Target based on a specified audience ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audiences. Only numbers formatted as strings are accepted (e.g. '1'). To add audiences to a new group, choose any string not currently being used on this ad group. To add audiences to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience to target.
                                        | oneOf **supplierAudienceAgeTarget** (SupplierAudienceAgeTarget) : [required] Target based on a specified audience age ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audience ages. Only numbers formatted as strings are accepted (e.g. '1'). To add audience ages to a new group, choose any string not currently being used on this ad group. To add audience ages to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience age to target.
                                        | oneOf **supplierAudienceGenderTarget** (SupplierAudienceGenderTarget) : [required] Target based on a specified audience gender ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audience genders. Only numbers formatted as strings are accepted (e.g. '1'). To add audience genders to a new group, choose any string not currently being used on this ad group. To add audience genders to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience gender to target.
                                        | oneOf **supplierAudienceInterestsTarget** (SupplierAudienceInterestsTarget) : [required] Target based on a specified audience interest ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audience interests. Only numbers formatted as strings are accepted (e.g. '1'). To add audience interests to a new group, choose any string not currently being used on this ad group. To add audience interests to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience interest to target.
                                        | oneOf **supplierAudienceMoodTarget** (SupplierAudienceMoodTarget) : [required] Target based on a specified audience mood ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audience moods. Only numbers formatted as strings are accepted (e.g. '1'). To add audience moods to a new group, choose any string not currently being used on this ad group. To add audience moods to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience mood to target.
                                        | oneOf **supplierAudienceInMarketTarget** (SupplierAudienceInMarketTarget) : [required] Target based on a specified audience in-market ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audience in-market segments. Only numbers formatted as strings are accepted (e.g. '1'). To add audience in-market segments to a new group, choose any string not currently being used on this ad group. To add audience in-market segments to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience in-market segment to target.
                                        | oneOf **supplierAudienceHouseholdIncomeTarget** (SupplierAudienceHouseholdIncomeTarget) : [required] Target based on a specified audience household income ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audience household incomes. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household incomes to a new group, choose any string not currently being used on this ad group. To add audience household incomes to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience household income to target.
                                        | oneOf **supplierAudienceEducationTarget** (SupplierAudienceEducationTarget) : [required] Target based on a specified audience education ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audience educations. Only numbers formatted as strings are accepted (e.g. '1'). To add audience educations to a new group, choose any string not currently being used on this ad group. To add audience educations to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience education to target.
                                        | oneOf **supplierAudienceHomeownershipTarget** (SupplierAudienceHomeownershipTarget) : [required] Target based on a specified audience homeownership ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audience homeownerships. Only numbers formatted as strings are accepted (e.g. '1'). To add audience homeownerships to a new group, choose any string not currently being used on this ad group. To add audience homeownerships to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience homeownership to target.
                                        | oneOf **supplierAudienceHouseholdCompositionTarget** (SupplierAudienceHouseholdCompositionTarget) : [required] Target based on a specified audience household composition ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audience household compositions. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household compositions to a new group, choose any string not currently being used on this ad group. To add audience household compositions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience household composition to target.
                                        | oneOf **supplierAudienceMaritalStatusTarget** (SupplierAudienceMaritalStatusTarget) : [required] Target based on a specified audience marital status ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audience marital statuses. Only numbers formatted as strings are accepted (e.g. '1'). To add audience marital statuses to a new group, choose any string not currently being used on this ad group. To add audience marital statuses to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience marital status to target.
                                        | oneOf **supplierAudienceSocioeconomicGroupTarget** (SupplierAudienceSocioeconomicGroupTarget) : [required] Target based on a specified audience socioeconomic group ID.
                                            | **groupId** (string) : [optional] The string identifying a group of audience socioeconomic groups. Only numbers formatted as strings are accepted (e.g. '1'). To add audience socioeconomic groups to a new group, choose any string not currently being used on this ad group. To add audience socioeconomic groups to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The audience socioeconomic group to target.
                                        | oneOf **supplierLocationTarget** (SupplierLocationTarget) : [required] Location target for supplier. Multiple locations can be used.
                                            | **supplierTargetItemId** (string) : [required] The geo location values to target.
                                        | oneOf **supplierDayPartTarget** (SupplierDayPartTarget) : [required] Supplier target based on time of day.
                                            | **dayOfWeek** (DayOfWeek) : [required] Enum [ FRIDAY, MONDAY, SATURDAY, SUNDAY, THURSDAY, TUESDAY, WEDNESDAY ]
                                            | **timeOfDay** (TimeOfDay) : [required]
                                                | **endTime** (string) : [required] Selected end time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                                | **startTime** (string) : [required] Selected start time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                            | **timeZoneType** (SupplierTargetingDaypartTimezoneType) : [optional] Enum [ DEAL, VIEWER ]
                                        | oneOf **supplierDayPartDayTarget** (SupplierDayPartDayTarget) : [required] Target based on a specified daypart day ID.
                                            | **groupId** (string) : [optional] The string identifying a group of daypart days. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart days to a new group, choose any string not currently being used on this ad group. To add daypart days to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The daypart day to target.
                                        | oneOf **supplierDayPartTimeTarget** (SupplierDayPartTimeTarget) : [required] Target based on a specified daypart time ID.
                                            | **groupId** (string) : [optional] The string identifying a group of daypart times. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart times to a new group, choose any string not currently being used on this ad group. To add daypart times to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The daypart time to target.
                                        | oneOf **supplierContentCategoryTarget** (SupplierContentCategoryTarget) : [required] Target based on a specified content category ID.
                                            | **groupId** (string) : [optional] The string identifying a group of content categories. Only numbers formatted as strings are accepted (e.g. '1'). To add content categories to a new group, choose any string not currently being used on this ad group. To add content categories to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The content category to target.
                                        | oneOf **supplierContentGenreTarget** (SupplierContentGenreTarget) : [required] Target based on a specified content genre ID.
                                            | **groupId** (string) : [optional] The string identifying a group of content genres. Only numbers formatted as strings are accepted (e.g. '1'). To add content genres to a new group, choose any string not currently being used on this ad group. To add content genres to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The content genre to target.
                                        | oneOf **supplierContentRatingTarget** (SupplierContentRatingTarget) : [required] Target based on a specified content rating ID.
                                            | **groupId** (string) : [optional] The string identifying a group of content ratings. Only numbers formatted as strings are accepted (e.g. '1'). To add content ratings to a new group, choose any string not currently being used on this ad group. To add content ratings to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The content rating to target.
                                        | oneOf **supplierContentSensitiveCategoryTarget** (SupplierContentSensitiveCategoryTarget) : [required] Target based on a specified content sensitive category ID.
                                            | **groupId** (string) : [optional] The string identifying a group of content sensitive categories. Only numbers formatted as strings are accepted (e.g. '1'). To add content sensitive categories to a new group, choose any string not currently being used on this ad group. To add content sensitive categories to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The content sensitive category to target.
                                        | oneOf **supplierDeviceTypeTarget** (SupplierDeviceTypeTarget) : [required] Target based on a specified device type ID.
                                            | **groupId** (string) : [optional] The string identifying a group of device types. Only numbers formatted as strings are accepted (e.g. '1'). To add device types to a new group, choose any string not currently being used on this ad group. To add device types to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The device type to target.
                                        | oneOf **supplierDeviceOperatingSystemTarget** (SupplierDeviceOperatingSystemTarget) : [required] Target based on a specified device operating system ID.
                                            | **groupId** (string) : [optional] The string identifying a group of device operating systems. Only numbers formatted as strings are accepted (e.g. '1'). To add device operating systems to a new group, choose any string not currently being used on this ad group. To add device operating systems to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The device operating system to target.
                                        | oneOf **supplierPositionVideoTarget** (SupplierPositionVideoTarget) : [required] Target based on a specified video position ID.
                                            | **groupId** (string) : [optional] The string identifying a group of video positions. Only numbers formatted as strings are accepted (e.g. '1'). To add video positions to a new group, choose any string not currently being used on this ad group. To add video positions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The video position to target.
                                        | oneOf **supplierAppTarget** (SupplierAppTarget) : [required] Target based on a specified app ID.
                                            | **groupId** (string) : [optional] The string identifying a group of apps. Only numbers formatted as strings are accepted (e.g. '1'). To add apps to a new group, choose any string not currently being used on this ad group. To add apps to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                            | **supplierTargetItemId** (string) : [required] The app to target.
                                    | **supplierTargetType** (SupplierTargetType) : [required] Enum [ APP, AUDIENCE, AUDIENCE_AGE, AUDIENCE_EDUCATION, AUDIENCE_GENDER, AUDIENCE_HOMEOWNERSHIP, AUDIENCE_HOUSEHOLD_COMPOSITION, AUDIENCE_HOUSEHOLD_INCOME, AUDIENCE_INTERESTS, AUDIENCE_IN_MARKET, AUDIENCE_MARITAL_STATUS, AUDIENCE_MOOD, AUDIENCE_SOCIOECONOMIC_GROUP, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_RATING, CONTENT_SENSITIVE_CATEGORY, DAYPART, DAYPART_DAY, DAYPART_TIME, DEVICE_OPERATING_SYSTEM, DEVICE_TYPE, LOCATION_CITY, LOCATION_COUNTRY, LOCATION_DESIGNATED_MARKET_AREA, LOCATION_METRO, LOCATION_POSTAL_CODE, LOCATION_REGION, POSITION_VIDEO ]
                                | **groupType** (SupplierGroupType) : [optional] Enum [ LOCATION ]
                            | **supplierTargetGroups** (list<SupplierTargetGroupConstraint>) : [optional] The supplier target groups that can be targeted and their constrained values. 0..49 items
                                | **groupConstraints** (list<SupplierTargetConstraint>) : [required] 1..49 items
                                    | **negative** (SupplierTargetValueConstraint) : [optional]
                                        | **maxValues** (int) : [optional] Maximum number of supplier targets of a supplier target type for a proposed deal. If this value is not present, then the max is limited by the schema of SupplierProposedDeal. int32
                                        | **minValues** (int) : [optional] Minimum number of supplier targets of a supplier target type for a proposed deal. If this value is not present, then there is no minimum. int32
                                    | **positive** (SupplierTargetValueConstraint) : [required]
                                        | **maxValues** (int) : [optional] Maximum number of supplier targets of a supplier target type for a proposed deal. If this value is not present, then the max is limited by the schema of SupplierProposedDeal. int32
                                        | **minValues** (int) : [optional] Minimum number of supplier targets of a supplier target type for a proposed deal. If this value is not present, then there is no minimum. int32
                                    | **supplierTargetType** (SupplierTargetType) : [required] Enum [ APP, AUDIENCE, AUDIENCE_AGE, AUDIENCE_EDUCATION, AUDIENCE_GENDER, AUDIENCE_HOMEOWNERSHIP, AUDIENCE_HOUSEHOLD_COMPOSITION, AUDIENCE_HOUSEHOLD_INCOME, AUDIENCE_INTERESTS, AUDIENCE_IN_MARKET, AUDIENCE_MARITAL_STATUS, AUDIENCE_MOOD, AUDIENCE_SOCIOECONOMIC_GROUP, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_RATING, CONTENT_SENSITIVE_CATEGORY, DAYPART, DAYPART_DAY, DAYPART_TIME, DEVICE_OPERATING_SYSTEM, DEVICE_TYPE, LOCATION_CITY, LOCATION_COUNTRY, LOCATION_DESIGNATED_MARKET_AREA, LOCATION_METRO, LOCATION_POSTAL_CODE, LOCATION_REGION, POSITION_VIDEO ]
                                | **groupName** (string) : [required]
                                | **supplierTargetGroupConstraintDetails** (SupplierTargetGroupConstraintDetails) : [optional]
                                    | oneOf **supplierTargetConstraintLocationDetails** (SupplierTargetConstraintLocationDetails) : [required]
                                        | **allowsRealTimeLocationOnly** (bool) : [required] Allows use of onlyUseRealTimeLocation in location targets for this supplier ad product. When enabled, targets customers based only on their real-time location rather than home location. Targeting based on home location may deliver when customers travel and their real-time location is outside the targeted locations, which can lead to discrepancies with reports that validate location based on real-time location.
                                | **supplierTargetGroupConstraintType** (SupplierTargetGroupConstraintType) : [optional] Enum [ LOCATION ]
                    | **country** (CountryCode) : [required] Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ]
                    | **creativeRequirementsOverride** (list<SupplierProposedDealCreativeRequirement>) : [optional] Creative requirements override for this specific country. If this field is present, even if empty, the root-level creativeRequirements should be ignored for this country configuration. 0..49 items
                        | **creativeRequirement** (SupplierProposedDealCreativeRequirements) : [required]
                            | oneOf **audioCreativeRequirements** (AudioCreativeRequirements) : [required] Audio creative requirements.
                                | **durationMs** (int) : [optional] Required duration for audio creatives in milliseconds. int32
                            | oneOf **videoCreativeRequirements** (VideoCreativeRequirements) : [required] Video creative requirements.
                                | **durationMs** (int) : [optional] Required duration for video creatives in milliseconds. int32
                                | **size** (Size) : [optional]
                                    | **height** (int) : [required] The height of the creative placement. int32
                                    | **width** (int) : [required] The width of the creative placement. int32
                            | oneOf **displayCreativeRequirements** (DisplayCreativeRequirements) : [required] Display creative requirements.
                                | **size** (Size) : [optional]
                                    | **height** (int) : [required] The height of the creative placement. int32
                                    | **width** (int) : [required] The width of the creative placement. int32
                        | **inventoryType** (InventoryType) : [required] Enum [ AUDIO, DISPLAY, ONLINE_VIDEO, STANDARD_DISPLAY, STREAMING_TV, VIDEO ]
                        | **languages** (list<LanguageIso>) : [optional] Languages available for this creative requirement. Enum [ aa, ab, ae, af, ak, am, an, ar, as, av, ay, az, ba, be, bg, bh, bi, bm, bn, bo, br, bs, ca, ce, ch, co, cr, cs, cu, cv, cy, da, de, dv, dz, ee, el, en, eo, es, et, eu, fa, ff, fi, fj, fo, fr, fy, ga, gd, gl, gn, gu, gv, ha, he, hi, ho, hr, ht, hu, hy, hz, ia, id, ie, ig, ii, ik, io, is, it, iu, ja, jv, ka, kg, ki, kj, kk, kl, km, kn, ko, kr, ks, ku, kv, kw, ky, la, lb, lg, li, ln, lo, lt, lu, lv, mg, mh, mi, mk, ml, mn, mr, ms, mt, my, na, nb, nd, ne, ng, nl, nn, no, nr, nv, ny, oc, oj, om, or, os, pa, pi, pl, ps, pt, qu, rm, rn, ro, ru, rw, sa, sc, sd, se, sg, si, sk, sl, sm, sn, so, sq, sr, ss, st, su, sv, sw, ta, te, tg, th, ti, tk, tl, tn, to, tr, ts, tt, tw, ty, ug, uk, ur, uz, ve, vi, vo, wa, wo, xh, yi, yo, za, zh, zu ] 0..100 items
                    | **currency** (CurrencyCode) : [optional] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                    | **timezone** (TimeZone) : [optional] Each complies with the ISO 8601 TZ identifier standard. Enum [ AMERICA_ANCHORAGE, AMERICA_CARACAS, AMERICA_CHICAGO, AMERICA_DENVER, AMERICA_HALIFAX, AMERICA_LOS_ANGELES, AMERICA_MEXICO_CITY, AMERICA_NEW_YORK, AMERICA_SAO_PAULO, AMERICA_ST_JOHNS, ASIA_ALMATY, ASIA_BAGHDAD, ASIA_BANGKOK, ASIA_DUBAI, ASIA_HONG_KONG, ASIA_KABUL, ASIA_KATHMANDU, ASIA_KOLKATA, ASIA_MAGADAN, ASIA_RIYADH, ASIA_SHANGHAI, ASIA_SINGAPORE, ASIA_TEHRAN, ASIA_TOKYO, ASIA_YEKATERINBURG, ASIA_YEREVAN, ATLANTIC_AZORES, ATLANTIC_SOUTH_GEORGIA, AUSTRALIA_BRISBANE, AUSTRALIA_DARWIN, AUSTRALIA_SYDNEY, EET, EUROPE_AMSTERDAM, EUROPE_ISTANBUL, EUROPE_LONDON, EUROPE_PARIS, EUROPE_STOCKHOLM, INDIAN_COCOS, PACIFIC_AUCKLAND, PACIFIC_FIJI, PACIFIC_HONOLULU, PACIFIC_KWAJALEIN, PACIFIC_MIDWAY, UTC ]
                | **creativeRequirements** (list<SupplierProposedDealCreativeRequirement>) : [optional] Creative requirements for this supplier ad product. 0..49 items
                    | **creativeRequirement** (SupplierProposedDealCreativeRequirements) : [required]
                        | oneOf **audioCreativeRequirements** (AudioCreativeRequirements) : [required] Audio creative requirements.
                            | **durationMs** (int) : [optional] Required duration for audio creatives in milliseconds. int32
                        | oneOf **videoCreativeRequirements** (VideoCreativeRequirements) : [required] Video creative requirements.
                            | **durationMs** (int) : [optional] Required duration for video creatives in milliseconds. int32
                            | **size** (Size) : [optional]
                                | **height** (int) : [required] The height of the creative placement. int32
                                | **width** (int) : [required] The width of the creative placement. int32
                        | oneOf **displayCreativeRequirements** (DisplayCreativeRequirements) : [required] Display creative requirements.
                            | **size** (Size) : [optional]
                                | **height** (int) : [required] The height of the creative placement. int32
                                | **width** (int) : [required] The width of the creative placement. int32
                    | **inventoryType** (InventoryType) : [required] Enum [ AUDIO, DISPLAY, ONLINE_VIDEO, STANDARD_DISPLAY, STREAMING_TV, VIDEO ]
                    | **languages** (list<LanguageIso>) : [optional] Languages available for this creative requirement. Enum [ aa, ab, ae, af, ak, am, an, ar, as, av, ay, az, ba, be, bg, bh, bi, bm, bn, bo, br, bs, ca, ce, ch, co, cr, cs, cu, cv, cy, da, de, dv, dz, ee, el, en, eo, es, et, eu, fa, ff, fi, fj, fo, fr, fy, ga, gd, gl, gn, gu, gv, ha, he, hi, ho, hr, ht, hu, hy, hz, ia, id, ie, ig, ii, ik, io, is, it, iu, ja, jv, ka, kg, ki, kj, kk, kl, km, kn, ko, kr, ks, ku, kv, kw, ky, la, lb, lg, li, ln, lo, lt, lu, lv, mg, mh, mi, mk, ml, mn, mr, ms, mt, my, na, nb, nd, ne, ng, nl, nn, no, nr, nv, ny, oc, oj, om, or, os, pa, pi, pl, ps, pt, qu, rm, rn, ro, ru, rw, sa, sc, sd, se, sg, si, sk, sl, sm, sn, so, sq, sr, ss, st, su, sv, sw, ta, te, tg, th, ti, tk, tl, tn, to, tr, ts, tt, tw, ty, ug, uk, ur, uz, ve, vi, vo, wa, wo, xh, yi, yo, za, zh, zu ] 0..100 items
                | **customPublisherDescription** (list<string>) : [optional] The unstructured name of this product, similar to customPublisherDescription in AdvertisingDeal. 0..49 items
                | **dealType** (AdvertisingDealType) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED, SHARE_OF_VOICE ]
                | **name** (string) : [required] The name of the supplier ad product. pattern ^[ -:<-z|]+$
                | **policyTerms** (SupplierAdProductPolicyTerms) : [optional] Policies that govern the behavior of a deal created from this product. A null member means the policy is undefined for this product.
                    | **autoTerminationPolicy** (AutoTerminationPolicy) : [optional] Auto-termination window for guaranteed deals. Reflects the latest supplier definition and can change over time.
                        | **inactiveDays** (int) : [optional] Number of days a guaranteed deal may remain inactive after its scheduled start date before the supplier auto-terminates it. Null means the inactive-deal window is undefined for this product. range 1..30 int32
                        | **pausedDays** (int) : [optional] Number of days a previously activated guaranteed deal may remain paused before the supplier auto-terminates it. Null means the paused-deal window is undefined for this product. range 1..30 int32
                | **priceType** (AdvertisingDealPriceType) : [optional] Enum [ FIXED_CPM, FIXED_PRICE, FLAT_FEE, FLOOR_RATE ]
                | **supplierAdProductExtension** (SupplierAdProductExtension) : [optional]
                    | oneOf **amazonMediaSupplierAdProductExtension** (AmazonMediaSupplierAdProductExtension) : [required] Amazon Media specific supplier ad product fields.
                        | **description** (string) : [optional] The description of the publisher product.
                | **supplierAdProductId** (string) : [required] The supplier ad product unique identifier.
                | **supplierAdProductType** (SupplierAdProductType) : [optional] Enum [ AMAZON_MEDIA, AMAZON_PUBLISHER_CLOUD, AMAZON_PUBLISHER_DIRECT ]
                | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination for this supplier ad product.
                | **supplierPublisherId** (list<string>) : [optional] The publisher ids associated with this supplier ad product. 0..49 items
            | **totalResults** (int) : [optional] int32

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
