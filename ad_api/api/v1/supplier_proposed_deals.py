from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class SupplierProposedDeals(Client):
    r"""
    SupplierProposedDeals(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified SupplierProposedDeals endpoints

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
    @sp_endpoint('/adsApi/v1/create/supplierProposedDeals', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def create_supplier_proposed_deals(self, **kwargs) -> ApiResponse:
        r"""
        create_supplier_proposed_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create SupplierProposedDeals (operationId: CreateSupplierProposedDeal)

        Create supplier proposed deal

        Request Body [Required]
            | **supplierProposedDeals** (list<SupplierProposedDealCreate>) : [required] 1..10 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertiserAccountId** (string) : [optional] The ADSP advertiserId for this proposal. If advertiserId is null, then we treat it as manager account level proposal.
                | **countries** (list<CountryCode>) : [optional] The country for the proposed deal. Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 0..49 items
                | **creativeRequirements** (list<CreateSupplierProposedDealCreativeRequirement>) : [optional] Creative requirements for this proposed deal. For Amazon Media, a video duration is required when the supplier ad product lists creative durations. At submission the duration must match one of those durations in whole seconds, and a duration sent when the product lists none is rejected. For Netflix, a supplied inventory type or video duration is checked at create against those the supplier ad product lists. 0..49 items
                    | **creativeRequirement** (CreateSupplierProposedDealCreativeRequirements) : [required]
                        | oneOf **audioCreativeRequirements** (CreateAudioCreativeRequirements) : [required] Audio creative requirements.
                            | **durationMs** (int) : [optional] Required duration for audio creatives in milliseconds. int32
                        | oneOf **displayCreativeRequirements** (CreateDisplayCreativeRequirements) : [required] Display creative requirements.
                            | **size** (CreateSize) : [optional]
                                | **height** (int) : [required] The height of the creative placement. int32
                                | **width** (int) : [required] The width of the creative placement. int32
                        | oneOf **videoCreativeRequirements** (CreateVideoCreativeRequirements) : [required] Video creative requirements.
                            | **durationMs** (int) : [optional] Required duration for video creatives in milliseconds. int32
                            | **size** (CreateSize) : [optional]
                                | **height** (int) : [required] The height of the creative placement. int32
                                | **width** (int) : [required] The width of the creative placement. int32
                    | **inventoryType** (InventoryType) : [required] Enum [ AUDIO, DISPLAY, ONLINE_VIDEO, STANDARD_DISPLAY, STREAMING_TV, VIDEO ]
                    | **languages** (list<LanguageIso>) : [optional] Languages available for this creative requirement. Enum [ aa, ab, ae, af, ak, am, an, ar, as, av, ay, az, ba, be, bg, bh, bi, bm, bn, bo, br, bs, ca, ce, ch, co, cr, cs, cu, cv, cy, da, de, dv, dz, ee, el, en, eo, es, et, eu, fa, ff, fi, fj, fo, fr, fy, ga, gd, gl, gn, gu, gv, ha, he, hi, ho, hr, ht, hu, hy, hz, ia, id, ie, ig, ii, ik, io, is, it, iu, ja, jv, ka, kg, ki, kj, kk, kl, km, kn, ko, kr, ks, ku, kv, kw, ky, la, lb, lg, li, ln, lo, lt, lu, lv, mg, mh, mi, mk, ml, mn, mr, ms, mt, my, na, nb, nd, ne, ng, nl, nn, no, nr, nv, ny, oc, oj, om, or, os, pa, pi, pl, ps, pt, qu, rm, rn, ro, ru, rw, sa, sc, sd, se, sg, si, sk, sl, sm, sn, so, sq, sr, ss, st, su, sv, sw, ta, te, tg, th, ti, tk, tl, tn, to, tr, ts, tt, tw, ty, ug, uk, ur, uz, ve, vi, vo, wa, wo, xh, yi, yo, za, zh, zu ] 0..100 items
                | **dealName** (string) : [required] The name of the deal. pattern ^[ -:<-z|]+$
                | **dealType** (AdvertisingDealType) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED, SHARE_OF_VOICE ]
                | **deliveryIntent** (CreateDeliveryIntent) : [optional] Delivery control configuration for proposed deals.
                    | **frequencyCap** (CreateFrequencyCap) : [optional] Frequency cap configuration.
                        | **frequencyCaps** (list<CreateFrequency>) : [optional] List of frequency caps for this deal. 0..49 items
                            | **eventCount** (int) : [optional] The number of events in a given frequency cap. range 1..500 int32
                            | **eventMaxCount** (int) : [required] The maximum number of times an EventType is served per user. For ADSP ad group, maximum supported value is 500. range 1..99000 int32
                            | **eventType** (EventType) : [optional] Enum [ IMPRESSION ]
                            | **extraFrequencyCapImpressionTypes** (list<ExtraFrequencyCapImpressionType>) : [optional] Add the additional types of impression to frequency cap. Default to empty list when not selected. Enum [ LinearTVImpression ] 0..10 items
                            | **frequencyTargetingSetting** (FrequencyTargetingSetting) : [required] Enum [ HOUSEHOLD, USER ]
                            | **timeCount** (int) : [optional] The value associated with the time and unit of time for this frequency cap. range 1..60 int32
                            | **timeUnit** (TimeUnit) : [optional] Enum [ DAYS, HOURS, MINUTES ]
                    | **goals** (CreateDeliveryIntentGoals) : [optional] Goals configuration for delivery intent.
                        | **deliveryIntentGoalsExtension** (CreateDeliveryIntentGoalsExtension) : [required]
                            | oneOf **amazonPublisherCloudDeliveryIntentGoals** (CreateAmazonPublisherCloudDeliveryIntentGoals) : [required] Amazon Publisher Cloud specific goals.
                                | **goals** (list<CreateAmazonPublisherServicesGoalDetails>) : [optional] List of goal details for APC. 0..49 items
                                    | **target** (int) : [optional] The target value for the goal. int32
                                    | **type** (AmazonPublisherServicesGoalTypes) : [required] AmazonPublisherServicesGoalTypes is an enum representing the goal types that are supported in AmazonPublisherService. ON_TARGET_REACH: On-target reach, the absolute number of people in your target audience that is being reached by a campaign. CLICK_THROUGH_RATE: Clickthrough rate, a ratio showing how often people who see your ad or free product listing end up clicking it. VIDEO_COMPLETION_RATE: Video Completion Rate, measures the percentage of viewers who watch a video ad all the way to the end. VIEW_THROUGH_RATE: View-Through Rate, measures how many viewers watch a video ad to completion. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ]
                                    | **unit** (AmazonPublisherServicesGoalTargetUnit) : [optional] Enum [ MILLICENT, PERCENTAGE ]
                            | oneOf **amazonPublisherDirectDeliveryIntentGoals** (CreateAmazonPublisherDirectDeliveryIntentGoals) : [required] Amazon Publisher Direct specific goals.
                                | **goals** (list<CreateAmazonPublisherServicesGoalDetails>) : [optional] List of goal details for APD. 0..49 items
                                    | **target** (int) : [optional] The target value for the goal. int32
                                    | **type** (AmazonPublisherServicesGoalTypes) : [required] AmazonPublisherServicesGoalTypes is an enum representing the goal types that are supported in AmazonPublisherService. ON_TARGET_REACH: On-target reach, the absolute number of people in your target audience that is being reached by a campaign. CLICK_THROUGH_RATE: Clickthrough rate, a ratio showing how often people who see your ad or free product listing end up clicking it. VIDEO_COMPLETION_RATE: Video Completion Rate, measures the percentage of viewers who watch a video ad all the way to the end. VIEW_THROUGH_RATE: View-Through Rate, measures how many viewers watch a video ad to completion. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ]
                                    | **unit** (AmazonPublisherServicesGoalTargetUnit) : [optional] Enum [ MILLICENT, PERCENTAGE ]
                | **description** (string) : [optional] The description of the deal.
                | **endDateTime** (string) : [required] The delivery end date. date-time
                | **notes** (list<CreateNotes>) : [optional] User provided notes for this proposed deal. 0..49 items
                    | **note** (string) : [required] The note content.
                    | **origin** (NoteOrigin) : [required] Enum [ BUYER, SUPPLIER ]
                | **startDateTime** (string) : [required] The delivery start date. date-time
                | **state** (CreateState) : [optional] The user defined state for the resource. For ADSP, campaign and ad group resources can only be created in the PAUSED state and must be updated to ENABLED to activate for delivery. Enum [ DRAFT, PROPOSED ]
                | **stateReason** (CreateSupplierStateReason) : [optional] Additional context for a resource's lifecycle state.
                    | **archiveReason** (SupplierArchiveReason) : [optional] Enum [ CREATED_ACCIDENTALLY, CREATED_FOR_TESTING, DUPLICATE, NEGOTIATIONS_TERMINATED, NOT_DELIVERING, PROLONGED_PAUSE, UNDERDELIVERING ]
                    | **description** (string) : [optional] A free text description providing context for the state.
                | **supplierAdProductId** (string) : [optional] The supplier ad product unique identifier. Required when creating Amazon Media, Amazon Publisher Direct, Amazon Publisher Cloud and Netflix proposed deals.
                | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination id for this deal.
                | **supplierProposalId** (string) : [required] This proposed deal's associated proposal unique id. Only 15 proposed deals may be associated with a proposal. Optional on update, except required when state is set to PROPOSED.
                | **supplierProposedDealExtension** (CreateSupplierProposedDealExtension) : [required]
                    | oneOf **amazonMediaProposedDealExtension** (CreateAmazonMediaProposedDealExtension) : [required] Amazon Media specific proposed deal attributes.
                        | **brandName** (string) : [optional] The brand name associated with the deals buyer. pattern ^[ -:<-z|]+$
                        | **productCategoryId** (list<string>) : [optional] A list of ADSP product categories. Only required for PG deals. 0..49 items
                | **supplierProposedDealType** (SupplierProposedDealType) : [optional] Enum [ AMAZON_MEDIA ]
                | **supplierPublisherId** (list<string>) : [optional] The publisher ids associated with this proposed deal. 0..49 items
                | **targeting** (list<CreateSupplierTargetGroup>) : [optional] Supplier targeting configuration. 0..49 items
                    | **groupDetails** (CreateSupplierGroupDetails) : [optional]
                        | oneOf **supplierLocationGroup** (CreateSupplierLocationGroup) : [required] Location group details for supplier.
                            | **onlyUseRealTimeLocation** (bool) : [optional] Only use real-time location for this group. Targeting customers based on home location may deliver when they travel and their real-time location is outside the targeted locations. This can lead to discrepancies with internal or external reports that validate location based on the real-time location. This setting may not be available to select if the selected supplier ad product requires using a specific value.
                    | **groupName** (string) : [required]
                    | **groupTargets** (list<CreateSupplierTarget>) : [required] 1..49 items
                        | **negative** (bool) : [optional] Indicates whether the target is negative or not. Negative targeting allows advertisers to provide intent where they do not want to show ads. Please ensure that the supplier for this target supports negative targeting before setting to true. If this field is not present, then negative is assumed to be false (meaning that a target is inclusive by default).
                        | **supplierTargetDetails** (CreateSupplierTargetDetails) : [required]
                            | oneOf **supplierAppTarget** (CreateSupplierAppTarget) : [required] Target based on a specified app ID.
                                | **groupId** (string) : [optional] The string identifying a group of apps. Only numbers formatted as strings are accepted (e.g. '1'). To add apps to a new group, choose any string not currently being used on this ad group. To add apps to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The app to target.
                            | oneOf **supplierAudienceAgeTarget** (CreateSupplierAudienceAgeTarget) : [required] Target based on a specified audience age ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience ages. Only numbers formatted as strings are accepted (e.g. '1'). To add audience ages to a new group, choose any string not currently being used on this ad group. To add audience ages to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience age to target.
                            | oneOf **supplierAudienceEducationTarget** (CreateSupplierAudienceEducationTarget) : [required] Target based on a specified audience education ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience educations. Only numbers formatted as strings are accepted (e.g. '1'). To add audience educations to a new group, choose any string not currently being used on this ad group. To add audience educations to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience education to target.
                            | oneOf **supplierAudienceGenderTarget** (CreateSupplierAudienceGenderTarget) : [required] Target based on a specified audience gender ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience genders. Only numbers formatted as strings are accepted (e.g. '1'). To add audience genders to a new group, choose any string not currently being used on this ad group. To add audience genders to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience gender to target.
                            | oneOf **supplierAudienceHomeownershipTarget** (CreateSupplierAudienceHomeownershipTarget) : [required] Target based on a specified audience homeownership ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience homeownerships. Only numbers formatted as strings are accepted (e.g. '1'). To add audience homeownerships to a new group, choose any string not currently being used on this ad group. To add audience homeownerships to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience homeownership to target.
                            | oneOf **supplierAudienceHouseholdCompositionTarget** (CreateSupplierAudienceHouseholdCompositionTarget) : [required] Target based on a specified audience household composition ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience household compositions. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household compositions to a new group, choose any string not currently being used on this ad group. To add audience household compositions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience household composition to target.
                            | oneOf **supplierAudienceHouseholdIncomeTarget** (CreateSupplierAudienceHouseholdIncomeTarget) : [required] Target based on a specified audience household income ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience household incomes. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household incomes to a new group, choose any string not currently being used on this ad group. To add audience household incomes to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience household income to target.
                            | oneOf **supplierAudienceInMarketTarget** (CreateSupplierAudienceInMarketTarget) : [required] Target based on a specified audience in-market ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience in-market segments. Only numbers formatted as strings are accepted (e.g. '1'). To add audience in-market segments to a new group, choose any string not currently being used on this ad group. To add audience in-market segments to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience in-market segment to target.
                            | oneOf **supplierAudienceInterestsTarget** (CreateSupplierAudienceInterestsTarget) : [required] Target based on a specified audience interest ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience interests. Only numbers formatted as strings are accepted (e.g. '1'). To add audience interests to a new group, choose any string not currently being used on this ad group. To add audience interests to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience interest to target.
                            | oneOf **supplierAudienceMaritalStatusTarget** (CreateSupplierAudienceMaritalStatusTarget) : [required] Target based on a specified audience marital status ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience marital statuses. Only numbers formatted as strings are accepted (e.g. '1'). To add audience marital statuses to a new group, choose any string not currently being used on this ad group. To add audience marital statuses to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience marital status to target.
                            | oneOf **supplierAudienceMoodTarget** (CreateSupplierAudienceMoodTarget) : [required] Target based on a specified audience mood ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience moods. Only numbers formatted as strings are accepted (e.g. '1'). To add audience moods to a new group, choose any string not currently being used on this ad group. To add audience moods to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience mood to target.
                            | oneOf **supplierAudienceSocioeconomicGroupTarget** (CreateSupplierAudienceSocioeconomicGroupTarget) : [required] Target based on a specified audience socioeconomic group ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience socioeconomic groups. Only numbers formatted as strings are accepted (e.g. '1'). To add audience socioeconomic groups to a new group, choose any string not currently being used on this ad group. To add audience socioeconomic groups to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience socioeconomic group to target.
                            | oneOf **supplierAudienceTarget** (CreateSupplierAudienceTarget) : [required] Target based on a specified audience ID.
                                | **groupId** (string) : [optional] The string identifying a group of audiences. Only numbers formatted as strings are accepted (e.g. '1'). To add audiences to a new group, choose any string not currently being used on this ad group. To add audiences to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience to target.
                            | oneOf **supplierContentCategoryTarget** (CreateSupplierContentCategoryTarget) : [required] Target based on a specified content category ID.
                                | **groupId** (string) : [optional] The string identifying a group of content categories. Only numbers formatted as strings are accepted (e.g. '1'). To add content categories to a new group, choose any string not currently being used on this ad group. To add content categories to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The content category to target.
                            | oneOf **supplierContentGenreTarget** (CreateSupplierContentGenreTarget) : [required] Target based on a specified content genre ID.
                                | **groupId** (string) : [optional] The string identifying a group of content genres. Only numbers formatted as strings are accepted (e.g. '1'). To add content genres to a new group, choose any string not currently being used on this ad group. To add content genres to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The content genre to target.
                            | oneOf **supplierContentRatingTarget** (CreateSupplierContentRatingTarget) : [required] Target based on a specified content rating ID.
                                | **groupId** (string) : [optional] The string identifying a group of content ratings. Only numbers formatted as strings are accepted (e.g. '1'). To add content ratings to a new group, choose any string not currently being used on this ad group. To add content ratings to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The content rating to target.
                            | oneOf **supplierContentSensitiveCategoryTarget** (CreateSupplierContentSensitiveCategoryTarget) : [required] Target based on a specified content sensitive category ID.
                                | **groupId** (string) : [optional] The string identifying a group of content sensitive categories. Only numbers formatted as strings are accepted (e.g. '1'). To add content sensitive categories to a new group, choose any string not currently being used on this ad group. To add content sensitive categories to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The content sensitive category to target.
                            | oneOf **supplierDayPartDayTarget** (CreateSupplierDayPartDayTarget) : [required] Target based on a specified daypart day ID.
                                | **groupId** (string) : [optional] The string identifying a group of daypart days. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart days to a new group, choose any string not currently being used on this ad group. To add daypart days to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The daypart day to target.
                            | oneOf **supplierDayPartTarget** (CreateSupplierDayPartTarget) : [required] Supplier target based on time of day.
                                | **dayOfWeek** (DayOfWeek) : [required] Enum [ FRIDAY, MONDAY, SATURDAY, SUNDAY, THURSDAY, TUESDAY, WEDNESDAY ]
                                | **timeOfDay** (CreateTimeOfDay) : [required]
                                    | **endTime** (string) : [required] Selected end time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                    | **startTime** (string) : [required] Selected start time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                | **timeZoneType** (SupplierTargetingDaypartTimezoneType) : [optional] Enum [ DEAL, VIEWER ]
                            | oneOf **supplierDayPartTimeTarget** (CreateSupplierDayPartTimeTarget) : [required] Target based on a specified daypart time ID.
                                | **groupId** (string) : [optional] The string identifying a group of daypart times. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart times to a new group, choose any string not currently being used on this ad group. To add daypart times to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The daypart time to target.
                            | oneOf **supplierDeviceOperatingSystemTarget** (CreateSupplierDeviceOperatingSystemTarget) : [required] Target based on a specified device operating system ID.
                                | **groupId** (string) : [optional] The string identifying a group of device operating systems. Only numbers formatted as strings are accepted (e.g. '1'). To add device operating systems to a new group, choose any string not currently being used on this ad group. To add device operating systems to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The device operating system to target.
                            | oneOf **supplierDeviceTypeTarget** (CreateSupplierDeviceTypeTarget) : [required] Target based on a specified device type ID.
                                | **groupId** (string) : [optional] The string identifying a group of device types. Only numbers formatted as strings are accepted (e.g. '1'). To add device types to a new group, choose any string not currently being used on this ad group. To add device types to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The device type to target.
                            | oneOf **supplierLocationTarget** (CreateSupplierLocationTarget) : [required] Location target for supplier. Multiple locations can be used.
                                | **supplierTargetItemId** (string) : [required] The geo location values to target.
                            | oneOf **supplierPositionVideoTarget** (CreateSupplierPositionVideoTarget) : [required] Target based on a specified video position ID.
                                | **groupId** (string) : [optional] The string identifying a group of video positions. Only numbers formatted as strings are accepted (e.g. '1'). To add video positions to a new group, choose any string not currently being used on this ad group. To add video positions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The video position to target.
                        | **supplierTargetType** (SupplierTargetType) : [required] Enum [ APP, AUDIENCE, AUDIENCE_AGE, AUDIENCE_EDUCATION, AUDIENCE_GENDER, AUDIENCE_HOMEOWNERSHIP, AUDIENCE_HOUSEHOLD_COMPOSITION, AUDIENCE_HOUSEHOLD_INCOME, AUDIENCE_INTERESTS, AUDIENCE_IN_MARKET, AUDIENCE_MARITAL_STATUS, AUDIENCE_MOOD, AUDIENCE_SOCIOECONOMIC_GROUP, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_RATING, CONTENT_SENSITIVE_CATEGORY, DAYPART, DAYPART_DAY, DAYPART_TIME, DEVICE_OPERATING_SYSTEM, DEVICE_TYPE, LOCATION_CITY, LOCATION_COUNTRY, LOCATION_DESIGNATED_MARKET_AREA, LOCATION_METRO, LOCATION_POSTAL_CODE, LOCATION_REGION, POSITION_VIDEO ]
                    | **groupType** (SupplierGroupType) : [optional] Enum [ LOCATION ]
                | **terms** (CreateAdvertisingDealTerms) : [required] Terms for a deal. Supports PA & PD deals along with both spend-based guarantees (standard PG) and share-of-voice based guarantees (PG-SOV).
                    | **budget** (CreateMonetaryBudget) : [optional]
                        | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                        | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                        | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                    | **guaranteed** (bool) : [required] If true, deal is PG Deal.
                    | **impressions** (int) : [optional] Representing the number of impressions for the deal. If the deal is guaranteed, this number should be provided. If the deal is non-guaranteed, this can be used to indicate how many impressions can be expected for the deal (as guidance). int32
                    | **marketplaceDeal** (bool) : [required] If true, deal is available to all Amazon DSP entities globally. Marketplace deals cannot be edited by individual buyers.
                    | **price** (CreateAdvertisingDealPrice) : [required]
                        | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                        | **priceType** (AdvertisingDealPriceType) : [required] Enum [ FIXED_CPM, FIXED_PRICE, FLAT_FEE, FLOOR_RATE ]
                        | **value** (float) : [required] The monetary amount of the price in the given currency. double
                    | **shareOfVoicePercentage** (float) : [optional] Guaranteed Share-of-voice Percentage of the advertising deal. Used for SOV-based PG deals. Value must be > 0 and <= 100. Mutually exclusive with budget. double

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..14 int32
            | **success** (list<SupplierProposedDealMultiStatusSuccess>) : [optional] 0..10 items
                | **index** (int) : [required] range 0..9 int32
                | **supplierProposedDeal** (SupplierProposedDeal) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertiserAccountId** (string) : [optional] The ADSP advertiserId for this proposal. If advertiserId is null, then we treat it as manager account level proposal.
                    | **advertisingDealId** (string) : [optional] The ADSP deal id for this proposed deal. Does not get created until the deal is submitted.
                    | **countries** (list<CountryCode>) : [optional] The country for the proposed deal. Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 0..49 items
                    | **creationDateTime** (string) : [required] The date time that the proposed deal was created. date-time
                    | **creativeRequirements** (list<SupplierProposedDealCreativeRequirement>) : [optional] Creative requirements for this proposed deal. For Amazon Media, a video duration is required when the supplier ad product lists creative durations. At submission the duration must match one of those durations in whole seconds, and a duration sent when the product lists none is rejected. For Netflix, a supplied inventory type or video duration is checked at create against those the supplier ad product lists. 0..49 items
                        | **creativeRequirement** (SupplierProposedDealCreativeRequirements) : [required]
                            | oneOf **audioCreativeRequirements** (AudioCreativeRequirements) : [required] Audio creative requirements.
                                | **durationMs** (int) : [optional] Required duration for audio creatives in milliseconds. int32
                            | oneOf **displayCreativeRequirements** (DisplayCreativeRequirements) : [required] Display creative requirements.
                                | **size** (Size) : [optional]
                                    | **height** (int) : [required] The height of the creative placement. int32
                                    | **width** (int) : [required] The width of the creative placement. int32
                            | oneOf **videoCreativeRequirements** (VideoCreativeRequirements) : [required] Video creative requirements.
                                | **durationMs** (int) : [optional] Required duration for video creatives in milliseconds. int32
                                | **size** (Size) : [optional]
                                    | **height** (int) : [required] The height of the creative placement. int32
                                    | **width** (int) : [required] The width of the creative placement. int32
                        | **inventoryType** (InventoryType) : [required] Enum [ AUDIO, DISPLAY, ONLINE_VIDEO, STANDARD_DISPLAY, STREAMING_TV, VIDEO ]
                        | **languages** (list<LanguageIso>) : [optional] Languages available for this creative requirement. Enum [ aa, ab, ae, af, ak, am, an, ar, as, av, ay, az, ba, be, bg, bh, bi, bm, bn, bo, br, bs, ca, ce, ch, co, cr, cs, cu, cv, cy, da, de, dv, dz, ee, el, en, eo, es, et, eu, fa, ff, fi, fj, fo, fr, fy, ga, gd, gl, gn, gu, gv, ha, he, hi, ho, hr, ht, hu, hy, hz, ia, id, ie, ig, ii, ik, io, is, it, iu, ja, jv, ka, kg, ki, kj, kk, kl, km, kn, ko, kr, ks, ku, kv, kw, ky, la, lb, lg, li, ln, lo, lt, lu, lv, mg, mh, mi, mk, ml, mn, mr, ms, mt, my, na, nb, nd, ne, ng, nl, nn, no, nr, nv, ny, oc, oj, om, or, os, pa, pi, pl, ps, pt, qu, rm, rn, ro, ru, rw, sa, sc, sd, se, sg, si, sk, sl, sm, sn, so, sq, sr, ss, st, su, sv, sw, ta, te, tg, th, ti, tk, tl, tn, to, tr, ts, tt, tw, ty, ug, uk, ur, uz, ve, vi, vo, wa, wo, xh, yi, yo, za, zh, zu ] 0..100 items
                    | **dealName** (string) : [required] The name of the deal. pattern ^[ -:<-z|]+$
                    | **dealStatus** (SupplierProposedDealStatus) : [required] Enum [ APPROVED, APPROVED_CURRENT, APPROVED_PENDING_REGISTRATION, CANCELLED, COUNTER_DRAFT, DRAFT, DRAFT_REVISION, ERROR, PENDING, REJECTED, REJECTED_REVISED, REVISED, REVISION_APPROVED_PENDING_REGISTRATION, SELLER_RESPONDED, SUBMITTED, SUBMITTED_REVISION, SUBMITTED_TERMINATE, TERMINATED, TERMINATED_PENDING_REGISTRATION ]
                    | **dealType** (AdvertisingDealType) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED, SHARE_OF_VOICE ]
                    | **deliveryIntent** (DeliveryIntent) : [optional] Delivery control configuration for proposed deals.
                        | **frequencyCap** (FrequencyCap) : [optional] Frequency cap configuration.
                            | **frequencyCaps** (list<Frequency>) : [optional] List of frequency caps for this deal. 0..49 items
                                | **eventCount** (int) : [optional] The number of events in a given frequency cap. range 1..500 int32
                                | **eventMaxCount** (int) : [required] The maximum number of times an EventType is served per user. For ADSP ad group, maximum supported value is 500. range 1..99000 int32
                                | **eventType** (EventType) : [optional] Enum [ IMPRESSION ]
                                | **extraFrequencyCapImpressionTypes** (list<ExtraFrequencyCapImpressionType>) : [optional] Add the additional types of impression to frequency cap. Default to empty list when not selected. Enum [ LinearTVImpression ] 0..10 items
                                | **frequencyTargetingSetting** (FrequencyTargetingSetting) : [required] Enum [ HOUSEHOLD, USER ]
                                | **timeCount** (int) : [optional] The value associated with the time and unit of time for this frequency cap. range 1..60 int32
                                | **timeUnit** (TimeUnit) : [optional] Enum [ DAYS, HOURS, MINUTES ]
                        | **goals** (DeliveryIntentGoals) : [optional] Goals configuration for delivery intent.
                            | **deliveryIntentGoalsExtension** (DeliveryIntentGoalsExtension) : [required]
                                | oneOf **amazonPublisherCloudDeliveryIntentGoals** (AmazonPublisherCloudDeliveryIntentGoals) : [required] Amazon Publisher Cloud specific goals.
                                    | **goals** (list<AmazonPublisherServicesGoalDetails>) : [optional] List of goal details for APC. 0..49 items
                                        | **target** (int) : [optional] The target value for the goal. int32
                                        | **type** (AmazonPublisherServicesGoalTypes) : [required] AmazonPublisherServicesGoalTypes is an enum representing the goal types that are supported in AmazonPublisherService. ON_TARGET_REACH: On-target reach, the absolute number of people in your target audience that is being reached by a campaign. CLICK_THROUGH_RATE: Clickthrough rate, a ratio showing how often people who see your ad or free product listing end up clicking it. VIDEO_COMPLETION_RATE: Video Completion Rate, measures the percentage of viewers who watch a video ad all the way to the end. VIEW_THROUGH_RATE: View-Through Rate, measures how many viewers watch a video ad to completion. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ]
                                        | **unit** (AmazonPublisherServicesGoalTargetUnit) : [optional] Enum [ MILLICENT, PERCENTAGE ]
                                | oneOf **amazonPublisherDirectDeliveryIntentGoals** (AmazonPublisherDirectDeliveryIntentGoals) : [required] Amazon Publisher Direct specific goals.
                                    | **goals** (list<AmazonPublisherServicesGoalDetails>) : [optional] List of goal details for APD. 0..49 items
                                        | **target** (int) : [optional] The target value for the goal. int32
                                        | **type** (AmazonPublisherServicesGoalTypes) : [required] AmazonPublisherServicesGoalTypes is an enum representing the goal types that are supported in AmazonPublisherService. ON_TARGET_REACH: On-target reach, the absolute number of people in your target audience that is being reached by a campaign. CLICK_THROUGH_RATE: Clickthrough rate, a ratio showing how often people who see your ad or free product listing end up clicking it. VIDEO_COMPLETION_RATE: Video Completion Rate, measures the percentage of viewers who watch a video ad all the way to the end. VIEW_THROUGH_RATE: View-Through Rate, measures how many viewers watch a video ad to completion. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ]
                                        | **unit** (AmazonPublisherServicesGoalTargetUnit) : [optional] Enum [ MILLICENT, PERCENTAGE ]
                    | **description** (string) : [optional] The description of the deal.
                    | **endDateTime** (string) : [required] The delivery end date. date-time
                    | **externalDealId** (string) : [optional] The supplier's deal id for this proposed deal. Does not get created until the deal is submitted.
                    | **forecast** (ForecastSummary) : [optional]
                        | oneOf **impressionsForecastSummary** (ImpressionsForecastSummary) : [required] Forecast summary for impressions.
                            | **availableImpressions** (int) : [required] The total impressions available for purchase. range 0..9223372036854776000 int64
                    | **lastUpdatedDateTime** (string) : [required] The date time that the proposed deal was last updated. date-time
                    | **notes** (list<Notes>) : [optional] User provided notes for this proposed deal. 0..49 items
                        | **note** (string) : [required] The note content.
                        | **origin** (NoteOrigin) : [required] Enum [ BUYER, SUPPLIER ]
                    | **startDateTime** (string) : [required] The delivery start date. date-time
                    | **state** (State) : [optional] The user defined state for the resource. For ADSP, campaign and ad group resources can only be created in the PAUSED state and must be updated to ENABLED to activate for delivery. Enum [ ARCHIVED, DRAFT, PROPOSED ]
                    | **stateReason** (SupplierStateReason) : [optional] Additional context for a resource's lifecycle state.
                        | **archiveReason** (SupplierArchiveReason) : [optional] Enum [ CREATED_ACCIDENTALLY, CREATED_FOR_TESTING, DUPLICATE, NEGOTIATIONS_TERMINATED, NOT_DELIVERING, PROLONGED_PAUSE, UNDERDELIVERING ]
                        | **description** (string) : [optional] A free text description providing context for the state.
                    | **submissionFailure** (SubmissionFailure) : [optional] Information about submission failure.
                        | **failures** (list<SubmissionFailureField>) : [optional] List of submission failure details. 0..49 items
                            | **code** (string) : [optional] The failure code.
                            | **message** (string) : [optional] The failure message.
                        | **traceId** (string) : [optional] Trace identifier for the submission failure.
                    | **supplierAdProductId** (string) : [optional] The supplier ad product unique identifier. Required when creating Amazon Media, Amazon Publisher Direct, Amazon Publisher Cloud and Netflix proposed deals.
                    | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination id for this deal.
                    | **supplierProposalId** (string) : [required] This proposed deal's associated proposal unique id. Only 15 proposed deals may be associated with a proposal. Optional on update, except required when state is set to PROPOSED.
                    | **supplierProposedDealExtension** (SupplierProposedDealExtension) : [required]
                        | oneOf **amazonMediaProposedDealExtension** (AmazonMediaProposedDealExtension) : [required] Amazon Media specific proposed deal attributes.
                            | **brandName** (string) : [optional] The brand name associated with the deals buyer. pattern ^[ -:<-z|]+$
                            | **productCategoryId** (list<string>) : [optional] A list of ADSP product categories. Only required for PG deals. 0..49 items
                    | **supplierProposedDealId** (string) : [required] The unique identifier for the proposed deal.
                    | **supplierProposedDealType** (SupplierProposedDealType) : [optional] Enum [ AMAZON_MEDIA ]
                    | **supplierPublisherId** (list<string>) : [optional] The publisher ids associated with this proposed deal. 0..49 items
                    | **targeting** (list<SupplierTargetGroup>) : [optional] Supplier targeting configuration. 0..49 items
                        | **groupDetails** (SupplierGroupDetails) : [optional]
                            | oneOf **supplierLocationGroup** (SupplierLocationGroup) : [required] Location group details for supplier.
                                | **onlyUseRealTimeLocation** (bool) : [optional] Only use real-time location for this group. Targeting customers based on home location may deliver when they travel and their real-time location is outside the targeted locations. This can lead to discrepancies with internal or external reports that validate location based on the real-time location. This setting may not be available to select if the selected supplier ad product requires using a specific value.
                        | **groupName** (string) : [required]
                        | **groupTargets** (list<SupplierTarget>) : [required] 1..49 items
                            | **negative** (bool) : [optional] Indicates whether the target is negative or not. Negative targeting allows advertisers to provide intent where they do not want to show ads. Please ensure that the supplier for this target supports negative targeting before setting to true. If this field is not present, then negative is assumed to be false (meaning that a target is inclusive by default).
                            | **supplierTargetDetails** (SupplierTargetDetails) : [required]
                                | oneOf **supplierAppTarget** (SupplierAppTarget) : [required] Target based on a specified app ID.
                                    | **groupId** (string) : [optional] The string identifying a group of apps. Only numbers formatted as strings are accepted (e.g. '1'). To add apps to a new group, choose any string not currently being used on this ad group. To add apps to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The app to target.
                                | oneOf **supplierAudienceAgeTarget** (SupplierAudienceAgeTarget) : [required] Target based on a specified audience age ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience ages. Only numbers formatted as strings are accepted (e.g. '1'). To add audience ages to a new group, choose any string not currently being used on this ad group. To add audience ages to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience age to target.
                                | oneOf **supplierAudienceEducationTarget** (SupplierAudienceEducationTarget) : [required] Target based on a specified audience education ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience educations. Only numbers formatted as strings are accepted (e.g. '1'). To add audience educations to a new group, choose any string not currently being used on this ad group. To add audience educations to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience education to target.
                                | oneOf **supplierAudienceGenderTarget** (SupplierAudienceGenderTarget) : [required] Target based on a specified audience gender ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience genders. Only numbers formatted as strings are accepted (e.g. '1'). To add audience genders to a new group, choose any string not currently being used on this ad group. To add audience genders to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience gender to target.
                                | oneOf **supplierAudienceHomeownershipTarget** (SupplierAudienceHomeownershipTarget) : [required] Target based on a specified audience homeownership ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience homeownerships. Only numbers formatted as strings are accepted (e.g. '1'). To add audience homeownerships to a new group, choose any string not currently being used on this ad group. To add audience homeownerships to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience homeownership to target.
                                | oneOf **supplierAudienceHouseholdCompositionTarget** (SupplierAudienceHouseholdCompositionTarget) : [required] Target based on a specified audience household composition ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience household compositions. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household compositions to a new group, choose any string not currently being used on this ad group. To add audience household compositions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience household composition to target.
                                | oneOf **supplierAudienceHouseholdIncomeTarget** (SupplierAudienceHouseholdIncomeTarget) : [required] Target based on a specified audience household income ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience household incomes. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household incomes to a new group, choose any string not currently being used on this ad group. To add audience household incomes to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience household income to target.
                                | oneOf **supplierAudienceInMarketTarget** (SupplierAudienceInMarketTarget) : [required] Target based on a specified audience in-market ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience in-market segments. Only numbers formatted as strings are accepted (e.g. '1'). To add audience in-market segments to a new group, choose any string not currently being used on this ad group. To add audience in-market segments to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience in-market segment to target.
                                | oneOf **supplierAudienceInterestsTarget** (SupplierAudienceInterestsTarget) : [required] Target based on a specified audience interest ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience interests. Only numbers formatted as strings are accepted (e.g. '1'). To add audience interests to a new group, choose any string not currently being used on this ad group. To add audience interests to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience interest to target.
                                | oneOf **supplierAudienceMaritalStatusTarget** (SupplierAudienceMaritalStatusTarget) : [required] Target based on a specified audience marital status ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience marital statuses. Only numbers formatted as strings are accepted (e.g. '1'). To add audience marital statuses to a new group, choose any string not currently being used on this ad group. To add audience marital statuses to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience marital status to target.
                                | oneOf **supplierAudienceMoodTarget** (SupplierAudienceMoodTarget) : [required] Target based on a specified audience mood ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience moods. Only numbers formatted as strings are accepted (e.g. '1'). To add audience moods to a new group, choose any string not currently being used on this ad group. To add audience moods to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience mood to target.
                                | oneOf **supplierAudienceSocioeconomicGroupTarget** (SupplierAudienceSocioeconomicGroupTarget) : [required] Target based on a specified audience socioeconomic group ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience socioeconomic groups. Only numbers formatted as strings are accepted (e.g. '1'). To add audience socioeconomic groups to a new group, choose any string not currently being used on this ad group. To add audience socioeconomic groups to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience socioeconomic group to target.
                                | oneOf **supplierAudienceTarget** (SupplierAudienceTarget) : [required] Target based on a specified audience ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audiences. Only numbers formatted as strings are accepted (e.g. '1'). To add audiences to a new group, choose any string not currently being used on this ad group. To add audiences to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience to target.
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
                                | oneOf **supplierDayPartDayTarget** (SupplierDayPartDayTarget) : [required] Target based on a specified daypart day ID.
                                    | **groupId** (string) : [optional] The string identifying a group of daypart days. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart days to a new group, choose any string not currently being used on this ad group. To add daypart days to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The daypart day to target.
                                | oneOf **supplierDayPartTarget** (SupplierDayPartTarget) : [required] Supplier target based on time of day.
                                    | **dayOfWeek** (DayOfWeek) : [required] Enum [ FRIDAY, MONDAY, SATURDAY, SUNDAY, THURSDAY, TUESDAY, WEDNESDAY ]
                                    | **timeOfDay** (TimeOfDay) : [required]
                                        | **endTime** (string) : [required] Selected end time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                        | **startTime** (string) : [required] Selected start time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                    | **timeZoneType** (SupplierTargetingDaypartTimezoneType) : [optional] Enum [ DEAL, VIEWER ]
                                | oneOf **supplierDayPartTimeTarget** (SupplierDayPartTimeTarget) : [required] Target based on a specified daypart time ID.
                                    | **groupId** (string) : [optional] The string identifying a group of daypart times. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart times to a new group, choose any string not currently being used on this ad group. To add daypart times to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The daypart time to target.
                                | oneOf **supplierDeviceOperatingSystemTarget** (SupplierDeviceOperatingSystemTarget) : [required] Target based on a specified device operating system ID.
                                    | **groupId** (string) : [optional] The string identifying a group of device operating systems. Only numbers formatted as strings are accepted (e.g. '1'). To add device operating systems to a new group, choose any string not currently being used on this ad group. To add device operating systems to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The device operating system to target.
                                | oneOf **supplierDeviceTypeTarget** (SupplierDeviceTypeTarget) : [required] Target based on a specified device type ID.
                                    | **groupId** (string) : [optional] The string identifying a group of device types. Only numbers formatted as strings are accepted (e.g. '1'). To add device types to a new group, choose any string not currently being used on this ad group. To add device types to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The device type to target.
                                | oneOf **supplierLocationTarget** (SupplierLocationTarget) : [required] Location target for supplier. Multiple locations can be used.
                                    | **supplierTargetItemId** (string) : [required] The geo location values to target.
                                | oneOf **supplierPositionVideoTarget** (SupplierPositionVideoTarget) : [required] Target based on a specified video position ID.
                                    | **groupId** (string) : [optional] The string identifying a group of video positions. Only numbers formatted as strings are accepted (e.g. '1'). To add video positions to a new group, choose any string not currently being used on this ad group. To add video positions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The video position to target.
                            | **supplierTargetType** (SupplierTargetType) : [required] Enum [ APP, AUDIENCE, AUDIENCE_AGE, AUDIENCE_EDUCATION, AUDIENCE_GENDER, AUDIENCE_HOMEOWNERSHIP, AUDIENCE_HOUSEHOLD_COMPOSITION, AUDIENCE_HOUSEHOLD_INCOME, AUDIENCE_INTERESTS, AUDIENCE_IN_MARKET, AUDIENCE_MARITAL_STATUS, AUDIENCE_MOOD, AUDIENCE_SOCIOECONOMIC_GROUP, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_RATING, CONTENT_SENSITIVE_CATEGORY, DAYPART, DAYPART_DAY, DAYPART_TIME, DEVICE_OPERATING_SYSTEM, DEVICE_TYPE, LOCATION_CITY, LOCATION_COUNTRY, LOCATION_DESIGNATED_MARKET_AREA, LOCATION_METRO, LOCATION_POSTAL_CODE, LOCATION_REGION, POSITION_VIDEO ]
                        | **groupType** (SupplierGroupType) : [optional] Enum [ LOCATION ]
                    | **terms** (AdvertisingDealTerms) : [required] Terms for a deal. Supports PA & PD deals along with both spend-based guarantees (standard PG) and share-of-voice based guarantees (PG-SOV).
                        | **budget** (MonetaryBudget) : [optional]
                            | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                            | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                            | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                        | **guaranteed** (bool) : [required] If true, deal is PG Deal.
                        | **impressions** (int) : [optional] Representing the number of impressions for the deal. If the deal is guaranteed, this number should be provided. If the deal is non-guaranteed, this can be used to indicate how many impressions can be expected for the deal (as guidance). int32
                        | **marketplaceDeal** (bool) : [required] If true, deal is available to all Amazon DSP entities globally. Marketplace deals cannot be edited by individual buyers.
                        | **price** (AdvertisingDealPrice) : [required]
                            | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                            | **priceType** (AdvertisingDealPriceType) : [required] Enum [ FIXED_CPM, FIXED_PRICE, FLAT_FEE, FLOOR_RATE ]
                            | **value** (float) : [required] The monetary amount of the price in the given currency. double
                        | **shareOfVoicePercentage** (float) : [optional] Guaranteed Share-of-voice Percentage of the advertising deal. Used for SOV-based PG deals. Value must be > 0 and <= 100. Mutually exclusive with budget. double
                    | **version** (int) : [optional] The version number of the proposed deal. int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            inventory_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    # Contract declares AccountId and the Manager variant
    # Amazon-Ads-Manager-AccountId; marked with the canonical
    # Manager header the client sends.
    @sp_endpoint('/adsApi/v1/query/supplierProposedDeals', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def query_supplier_proposed_deals(self, **kwargs) -> ApiResponse:
        r"""
        query_supplier_proposed_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query SupplierProposedDeals (operationId: QuerySupplierProposedDeal)

        Query supplier proposed deals

        Request Body [Required]
            | **adProductFilter** (SupplierProposedDealAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] Enum [ AMAZON_DSP ] 1..1 items
            | **advertiserAccountIdFilter** (SupplierProposedDealAdvertiserAccountIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..10 items
            | **advertisingDealIdFilter** (SupplierProposedDealAdvertisingDealIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..50 items
            | **dealNameFilter** (SupplierProposedDealSupplierNameFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items
            | **dealStatusFilter** (SupplierProposedDealSupplierProposedDealStatusFilter) : [optional]
                | **include** (list<SupplierProposedDealStatus>) : [required] Enum [ APPROVED, APPROVED_CURRENT, APPROVED_PENDING_REGISTRATION, CANCELLED, COUNTER_DRAFT, DRAFT, DRAFT_REVISION, ERROR, PENDING, REJECTED, REJECTED_REVISED, REVISED, REVISION_APPROVED_PENDING_REGISTRATION, SELLER_RESPONDED, SUBMITTED, SUBMITTED_REVISION, SUBMITTED_TERMINATE, TERMINATED, TERMINATED_PENDING_REGISTRATION ] 1..20 items
            | **dealTypeFilter** (SupplierProposedDealAdvertisingDealTypeFilter) : [optional]
                | **include** (list<AdvertisingDealType>) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED, SHARE_OF_VOICE ] 1..10 items
            | **endDateTimeFilter** (SupplierProposedDealEndDateTimeFilter) : [optional]
                | **include** (list<string>) : [required] date-time 1..2 items
            | **externalDealIdFilter** (SupplierProposedDealExternalDealIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..50 items
            | **maxResults** (int) : [optional] default 10 range 1..100 int32
            | **nextToken** (string) : [optional]
            | **startDateTimeFilter** (SupplierProposedDealStartDateTimeFilter) : [optional]
                | **include** (list<string>) : [required] date-time 1..2 items
            | **supplierProposalDestinationIdFilter** (SupplierProposedDealSupplierProposalDestinationIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..10 items
            | **supplierProposalIdFilter** (SupplierProposedDealSupplierProposalIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..50 items
            | **supplierProposedDealIdFilter** (SupplierProposedDealSupplierProposedDealIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..50 items
            | **valueFilter** (SupplierProposedDealMonetaryValueFilter) : [optional]
                | **include** (list<float>) : [required] double 1..2 items

        Returns
            ApiResponse (200)

            | **nextToken** (string) : [optional]
            | **supplierProposedDeals** (list<SupplierProposedDeal>) : [optional] 0..100 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertiserAccountId** (string) : [optional] The ADSP advertiserId for this proposal. If advertiserId is null, then we treat it as manager account level proposal.
                | **advertisingDealId** (string) : [optional] The ADSP deal id for this proposed deal. Does not get created until the deal is submitted.
                | **countries** (list<CountryCode>) : [optional] The country for the proposed deal. Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 0..49 items
                | **creationDateTime** (string) : [required] The date time that the proposed deal was created. date-time
                | **creativeRequirements** (list<SupplierProposedDealCreativeRequirement>) : [optional] Creative requirements for this proposed deal. For Amazon Media, a video duration is required when the supplier ad product lists creative durations. At submission the duration must match one of those durations in whole seconds, and a duration sent when the product lists none is rejected. For Netflix, a supplied inventory type or video duration is checked at create against those the supplier ad product lists. 0..49 items
                    | **creativeRequirement** (SupplierProposedDealCreativeRequirements) : [required]
                        | oneOf **audioCreativeRequirements** (AudioCreativeRequirements) : [required] Audio creative requirements.
                            | **durationMs** (int) : [optional] Required duration for audio creatives in milliseconds. int32
                        | oneOf **displayCreativeRequirements** (DisplayCreativeRequirements) : [required] Display creative requirements.
                            | **size** (Size) : [optional]
                                | **height** (int) : [required] The height of the creative placement. int32
                                | **width** (int) : [required] The width of the creative placement. int32
                        | oneOf **videoCreativeRequirements** (VideoCreativeRequirements) : [required] Video creative requirements.
                            | **durationMs** (int) : [optional] Required duration for video creatives in milliseconds. int32
                            | **size** (Size) : [optional]
                                | **height** (int) : [required] The height of the creative placement. int32
                                | **width** (int) : [required] The width of the creative placement. int32
                    | **inventoryType** (InventoryType) : [required] Enum [ AUDIO, DISPLAY, ONLINE_VIDEO, STANDARD_DISPLAY, STREAMING_TV, VIDEO ]
                    | **languages** (list<LanguageIso>) : [optional] Languages available for this creative requirement. Enum [ aa, ab, ae, af, ak, am, an, ar, as, av, ay, az, ba, be, bg, bh, bi, bm, bn, bo, br, bs, ca, ce, ch, co, cr, cs, cu, cv, cy, da, de, dv, dz, ee, el, en, eo, es, et, eu, fa, ff, fi, fj, fo, fr, fy, ga, gd, gl, gn, gu, gv, ha, he, hi, ho, hr, ht, hu, hy, hz, ia, id, ie, ig, ii, ik, io, is, it, iu, ja, jv, ka, kg, ki, kj, kk, kl, km, kn, ko, kr, ks, ku, kv, kw, ky, la, lb, lg, li, ln, lo, lt, lu, lv, mg, mh, mi, mk, ml, mn, mr, ms, mt, my, na, nb, nd, ne, ng, nl, nn, no, nr, nv, ny, oc, oj, om, or, os, pa, pi, pl, ps, pt, qu, rm, rn, ro, ru, rw, sa, sc, sd, se, sg, si, sk, sl, sm, sn, so, sq, sr, ss, st, su, sv, sw, ta, te, tg, th, ti, tk, tl, tn, to, tr, ts, tt, tw, ty, ug, uk, ur, uz, ve, vi, vo, wa, wo, xh, yi, yo, za, zh, zu ] 0..100 items
                | **dealName** (string) : [required] The name of the deal. pattern ^[ -:<-z|]+$
                | **dealStatus** (SupplierProposedDealStatus) : [required] Enum [ APPROVED, APPROVED_CURRENT, APPROVED_PENDING_REGISTRATION, CANCELLED, COUNTER_DRAFT, DRAFT, DRAFT_REVISION, ERROR, PENDING, REJECTED, REJECTED_REVISED, REVISED, REVISION_APPROVED_PENDING_REGISTRATION, SELLER_RESPONDED, SUBMITTED, SUBMITTED_REVISION, SUBMITTED_TERMINATE, TERMINATED, TERMINATED_PENDING_REGISTRATION ]
                | **dealType** (AdvertisingDealType) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED, SHARE_OF_VOICE ]
                | **deliveryIntent** (DeliveryIntent) : [optional] Delivery control configuration for proposed deals.
                    | **frequencyCap** (FrequencyCap) : [optional] Frequency cap configuration.
                        | **frequencyCaps** (list<Frequency>) : [optional] List of frequency caps for this deal. 0..49 items
                            | **eventCount** (int) : [optional] The number of events in a given frequency cap. range 1..500 int32
                            | **eventMaxCount** (int) : [required] The maximum number of times an EventType is served per user. For ADSP ad group, maximum supported value is 500. range 1..99000 int32
                            | **eventType** (EventType) : [optional] Enum [ IMPRESSION ]
                            | **extraFrequencyCapImpressionTypes** (list<ExtraFrequencyCapImpressionType>) : [optional] Add the additional types of impression to frequency cap. Default to empty list when not selected. Enum [ LinearTVImpression ] 0..10 items
                            | **frequencyTargetingSetting** (FrequencyTargetingSetting) : [required] Enum [ HOUSEHOLD, USER ]
                            | **timeCount** (int) : [optional] The value associated with the time and unit of time for this frequency cap. range 1..60 int32
                            | **timeUnit** (TimeUnit) : [optional] Enum [ DAYS, HOURS, MINUTES ]
                    | **goals** (DeliveryIntentGoals) : [optional] Goals configuration for delivery intent.
                        | **deliveryIntentGoalsExtension** (DeliveryIntentGoalsExtension) : [required]
                            | oneOf **amazonPublisherCloudDeliveryIntentGoals** (AmazonPublisherCloudDeliveryIntentGoals) : [required] Amazon Publisher Cloud specific goals.
                                | **goals** (list<AmazonPublisherServicesGoalDetails>) : [optional] List of goal details for APC. 0..49 items
                                    | **target** (int) : [optional] The target value for the goal. int32
                                    | **type** (AmazonPublisherServicesGoalTypes) : [required] AmazonPublisherServicesGoalTypes is an enum representing the goal types that are supported in AmazonPublisherService. ON_TARGET_REACH: On-target reach, the absolute number of people in your target audience that is being reached by a campaign. CLICK_THROUGH_RATE: Clickthrough rate, a ratio showing how often people who see your ad or free product listing end up clicking it. VIDEO_COMPLETION_RATE: Video Completion Rate, measures the percentage of viewers who watch a video ad all the way to the end. VIEW_THROUGH_RATE: View-Through Rate, measures how many viewers watch a video ad to completion. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ]
                                    | **unit** (AmazonPublisherServicesGoalTargetUnit) : [optional] Enum [ MILLICENT, PERCENTAGE ]
                            | oneOf **amazonPublisherDirectDeliveryIntentGoals** (AmazonPublisherDirectDeliveryIntentGoals) : [required] Amazon Publisher Direct specific goals.
                                | **goals** (list<AmazonPublisherServicesGoalDetails>) : [optional] List of goal details for APD. 0..49 items
                                    | **target** (int) : [optional] The target value for the goal. int32
                                    | **type** (AmazonPublisherServicesGoalTypes) : [required] AmazonPublisherServicesGoalTypes is an enum representing the goal types that are supported in AmazonPublisherService. ON_TARGET_REACH: On-target reach, the absolute number of people in your target audience that is being reached by a campaign. CLICK_THROUGH_RATE: Clickthrough rate, a ratio showing how often people who see your ad or free product listing end up clicking it. VIDEO_COMPLETION_RATE: Video Completion Rate, measures the percentage of viewers who watch a video ad all the way to the end. VIEW_THROUGH_RATE: View-Through Rate, measures how many viewers watch a video ad to completion. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ]
                                    | **unit** (AmazonPublisherServicesGoalTargetUnit) : [optional] Enum [ MILLICENT, PERCENTAGE ]
                | **description** (string) : [optional] The description of the deal.
                | **endDateTime** (string) : [required] The delivery end date. date-time
                | **externalDealId** (string) : [optional] The supplier's deal id for this proposed deal. Does not get created until the deal is submitted.
                | **forecast** (ForecastSummary) : [optional]
                    | oneOf **impressionsForecastSummary** (ImpressionsForecastSummary) : [required] Forecast summary for impressions.
                        | **availableImpressions** (int) : [required] The total impressions available for purchase. range 0..9223372036854776000 int64
                | **lastUpdatedDateTime** (string) : [required] The date time that the proposed deal was last updated. date-time
                | **notes** (list<Notes>) : [optional] User provided notes for this proposed deal. 0..49 items
                    | **note** (string) : [required] The note content.
                    | **origin** (NoteOrigin) : [required] Enum [ BUYER, SUPPLIER ]
                | **startDateTime** (string) : [required] The delivery start date. date-time
                | **state** (State) : [optional] The user defined state for the resource. For ADSP, campaign and ad group resources can only be created in the PAUSED state and must be updated to ENABLED to activate for delivery. Enum [ ARCHIVED, DRAFT, PROPOSED ]
                | **stateReason** (SupplierStateReason) : [optional] Additional context for a resource's lifecycle state.
                    | **archiveReason** (SupplierArchiveReason) : [optional] Enum [ CREATED_ACCIDENTALLY, CREATED_FOR_TESTING, DUPLICATE, NEGOTIATIONS_TERMINATED, NOT_DELIVERING, PROLONGED_PAUSE, UNDERDELIVERING ]
                    | **description** (string) : [optional] A free text description providing context for the state.
                | **submissionFailure** (SubmissionFailure) : [optional] Information about submission failure.
                    | **failures** (list<SubmissionFailureField>) : [optional] List of submission failure details. 0..49 items
                        | **code** (string) : [optional] The failure code.
                        | **message** (string) : [optional] The failure message.
                    | **traceId** (string) : [optional] Trace identifier for the submission failure.
                | **supplierAdProductId** (string) : [optional] The supplier ad product unique identifier. Required when creating Amazon Media, Amazon Publisher Direct, Amazon Publisher Cloud and Netflix proposed deals.
                | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination id for this deal.
                | **supplierProposalId** (string) : [required] This proposed deal's associated proposal unique id. Only 15 proposed deals may be associated with a proposal. Optional on update, except required when state is set to PROPOSED.
                | **supplierProposedDealExtension** (SupplierProposedDealExtension) : [required]
                    | oneOf **amazonMediaProposedDealExtension** (AmazonMediaProposedDealExtension) : [required] Amazon Media specific proposed deal attributes.
                        | **brandName** (string) : [optional] The brand name associated with the deals buyer. pattern ^[ -:<-z|]+$
                        | **productCategoryId** (list<string>) : [optional] A list of ADSP product categories. Only required for PG deals. 0..49 items
                | **supplierProposedDealId** (string) : [required] The unique identifier for the proposed deal.
                | **supplierProposedDealType** (SupplierProposedDealType) : [optional] Enum [ AMAZON_MEDIA ]
                | **supplierPublisherId** (list<string>) : [optional] The publisher ids associated with this proposed deal. 0..49 items
                | **targeting** (list<SupplierTargetGroup>) : [optional] Supplier targeting configuration. 0..49 items
                    | **groupDetails** (SupplierGroupDetails) : [optional]
                        | oneOf **supplierLocationGroup** (SupplierLocationGroup) : [required] Location group details for supplier.
                            | **onlyUseRealTimeLocation** (bool) : [optional] Only use real-time location for this group. Targeting customers based on home location may deliver when they travel and their real-time location is outside the targeted locations. This can lead to discrepancies with internal or external reports that validate location based on the real-time location. This setting may not be available to select if the selected supplier ad product requires using a specific value.
                    | **groupName** (string) : [required]
                    | **groupTargets** (list<SupplierTarget>) : [required] 1..49 items
                        | **negative** (bool) : [optional] Indicates whether the target is negative or not. Negative targeting allows advertisers to provide intent where they do not want to show ads. Please ensure that the supplier for this target supports negative targeting before setting to true. If this field is not present, then negative is assumed to be false (meaning that a target is inclusive by default).
                        | **supplierTargetDetails** (SupplierTargetDetails) : [required]
                            | oneOf **supplierAppTarget** (SupplierAppTarget) : [required] Target based on a specified app ID.
                                | **groupId** (string) : [optional] The string identifying a group of apps. Only numbers formatted as strings are accepted (e.g. '1'). To add apps to a new group, choose any string not currently being used on this ad group. To add apps to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The app to target.
                            | oneOf **supplierAudienceAgeTarget** (SupplierAudienceAgeTarget) : [required] Target based on a specified audience age ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience ages. Only numbers formatted as strings are accepted (e.g. '1'). To add audience ages to a new group, choose any string not currently being used on this ad group. To add audience ages to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience age to target.
                            | oneOf **supplierAudienceEducationTarget** (SupplierAudienceEducationTarget) : [required] Target based on a specified audience education ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience educations. Only numbers formatted as strings are accepted (e.g. '1'). To add audience educations to a new group, choose any string not currently being used on this ad group. To add audience educations to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience education to target.
                            | oneOf **supplierAudienceGenderTarget** (SupplierAudienceGenderTarget) : [required] Target based on a specified audience gender ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience genders. Only numbers formatted as strings are accepted (e.g. '1'). To add audience genders to a new group, choose any string not currently being used on this ad group. To add audience genders to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience gender to target.
                            | oneOf **supplierAudienceHomeownershipTarget** (SupplierAudienceHomeownershipTarget) : [required] Target based on a specified audience homeownership ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience homeownerships. Only numbers formatted as strings are accepted (e.g. '1'). To add audience homeownerships to a new group, choose any string not currently being used on this ad group. To add audience homeownerships to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience homeownership to target.
                            | oneOf **supplierAudienceHouseholdCompositionTarget** (SupplierAudienceHouseholdCompositionTarget) : [required] Target based on a specified audience household composition ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience household compositions. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household compositions to a new group, choose any string not currently being used on this ad group. To add audience household compositions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience household composition to target.
                            | oneOf **supplierAudienceHouseholdIncomeTarget** (SupplierAudienceHouseholdIncomeTarget) : [required] Target based on a specified audience household income ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience household incomes. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household incomes to a new group, choose any string not currently being used on this ad group. To add audience household incomes to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience household income to target.
                            | oneOf **supplierAudienceInMarketTarget** (SupplierAudienceInMarketTarget) : [required] Target based on a specified audience in-market ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience in-market segments. Only numbers formatted as strings are accepted (e.g. '1'). To add audience in-market segments to a new group, choose any string not currently being used on this ad group. To add audience in-market segments to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience in-market segment to target.
                            | oneOf **supplierAudienceInterestsTarget** (SupplierAudienceInterestsTarget) : [required] Target based on a specified audience interest ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience interests. Only numbers formatted as strings are accepted (e.g. '1'). To add audience interests to a new group, choose any string not currently being used on this ad group. To add audience interests to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience interest to target.
                            | oneOf **supplierAudienceMaritalStatusTarget** (SupplierAudienceMaritalStatusTarget) : [required] Target based on a specified audience marital status ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience marital statuses. Only numbers formatted as strings are accepted (e.g. '1'). To add audience marital statuses to a new group, choose any string not currently being used on this ad group. To add audience marital statuses to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience marital status to target.
                            | oneOf **supplierAudienceMoodTarget** (SupplierAudienceMoodTarget) : [required] Target based on a specified audience mood ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience moods. Only numbers formatted as strings are accepted (e.g. '1'). To add audience moods to a new group, choose any string not currently being used on this ad group. To add audience moods to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience mood to target.
                            | oneOf **supplierAudienceSocioeconomicGroupTarget** (SupplierAudienceSocioeconomicGroupTarget) : [required] Target based on a specified audience socioeconomic group ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience socioeconomic groups. Only numbers formatted as strings are accepted (e.g. '1'). To add audience socioeconomic groups to a new group, choose any string not currently being used on this ad group. To add audience socioeconomic groups to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience socioeconomic group to target.
                            | oneOf **supplierAudienceTarget** (SupplierAudienceTarget) : [required] Target based on a specified audience ID.
                                | **groupId** (string) : [optional] The string identifying a group of audiences. Only numbers formatted as strings are accepted (e.g. '1'). To add audiences to a new group, choose any string not currently being used on this ad group. To add audiences to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience to target.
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
                            | oneOf **supplierDayPartDayTarget** (SupplierDayPartDayTarget) : [required] Target based on a specified daypart day ID.
                                | **groupId** (string) : [optional] The string identifying a group of daypart days. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart days to a new group, choose any string not currently being used on this ad group. To add daypart days to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The daypart day to target.
                            | oneOf **supplierDayPartTarget** (SupplierDayPartTarget) : [required] Supplier target based on time of day.
                                | **dayOfWeek** (DayOfWeek) : [required] Enum [ FRIDAY, MONDAY, SATURDAY, SUNDAY, THURSDAY, TUESDAY, WEDNESDAY ]
                                | **timeOfDay** (TimeOfDay) : [required]
                                    | **endTime** (string) : [required] Selected end time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                    | **startTime** (string) : [required] Selected start time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                | **timeZoneType** (SupplierTargetingDaypartTimezoneType) : [optional] Enum [ DEAL, VIEWER ]
                            | oneOf **supplierDayPartTimeTarget** (SupplierDayPartTimeTarget) : [required] Target based on a specified daypart time ID.
                                | **groupId** (string) : [optional] The string identifying a group of daypart times. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart times to a new group, choose any string not currently being used on this ad group. To add daypart times to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The daypart time to target.
                            | oneOf **supplierDeviceOperatingSystemTarget** (SupplierDeviceOperatingSystemTarget) : [required] Target based on a specified device operating system ID.
                                | **groupId** (string) : [optional] The string identifying a group of device operating systems. Only numbers formatted as strings are accepted (e.g. '1'). To add device operating systems to a new group, choose any string not currently being used on this ad group. To add device operating systems to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The device operating system to target.
                            | oneOf **supplierDeviceTypeTarget** (SupplierDeviceTypeTarget) : [required] Target based on a specified device type ID.
                                | **groupId** (string) : [optional] The string identifying a group of device types. Only numbers formatted as strings are accepted (e.g. '1'). To add device types to a new group, choose any string not currently being used on this ad group. To add device types to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The device type to target.
                            | oneOf **supplierLocationTarget** (SupplierLocationTarget) : [required] Location target for supplier. Multiple locations can be used.
                                | **supplierTargetItemId** (string) : [required] The geo location values to target.
                            | oneOf **supplierPositionVideoTarget** (SupplierPositionVideoTarget) : [required] Target based on a specified video position ID.
                                | **groupId** (string) : [optional] The string identifying a group of video positions. Only numbers formatted as strings are accepted (e.g. '1'). To add video positions to a new group, choose any string not currently being used on this ad group. To add video positions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The video position to target.
                        | **supplierTargetType** (SupplierTargetType) : [required] Enum [ APP, AUDIENCE, AUDIENCE_AGE, AUDIENCE_EDUCATION, AUDIENCE_GENDER, AUDIENCE_HOMEOWNERSHIP, AUDIENCE_HOUSEHOLD_COMPOSITION, AUDIENCE_HOUSEHOLD_INCOME, AUDIENCE_INTERESTS, AUDIENCE_IN_MARKET, AUDIENCE_MARITAL_STATUS, AUDIENCE_MOOD, AUDIENCE_SOCIOECONOMIC_GROUP, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_RATING, CONTENT_SENSITIVE_CATEGORY, DAYPART, DAYPART_DAY, DAYPART_TIME, DEVICE_OPERATING_SYSTEM, DEVICE_TYPE, LOCATION_CITY, LOCATION_COUNTRY, LOCATION_DESIGNATED_MARKET_AREA, LOCATION_METRO, LOCATION_POSTAL_CODE, LOCATION_REGION, POSITION_VIDEO ]
                    | **groupType** (SupplierGroupType) : [optional] Enum [ LOCATION ]
                | **terms** (AdvertisingDealTerms) : [required] Terms for a deal. Supports PA & PD deals along with both spend-based guarantees (standard PG) and share-of-voice based guarantees (PG-SOV).
                    | **budget** (MonetaryBudget) : [optional]
                        | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                        | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                        | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                    | **guaranteed** (bool) : [required] If true, deal is PG Deal.
                    | **impressions** (int) : [optional] Representing the number of impressions for the deal. If the deal is guaranteed, this number should be provided. If the deal is non-guaranteed, this can be used to indicate how many impressions can be expected for the deal (as guidance). int32
                    | **marketplaceDeal** (bool) : [required] If true, deal is available to all Amazon DSP entities globally. Marketplace deals cannot be edited by individual buyers.
                    | **price** (AdvertisingDealPrice) : [required]
                        | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                        | **priceType** (AdvertisingDealPriceType) : [required] Enum [ FIXED_CPM, FIXED_PRICE, FLAT_FEE, FLOOR_RATE ]
                        | **value** (float) : [required] The monetary amount of the price in the given currency. double
                    | **shareOfVoicePercentage** (float) : [optional] Guaranteed Share-of-voice Percentage of the advertising deal. Used for SOV-based PG deals. Value must be > 0 and <= 100. Mutually exclusive with budget. double
                | **version** (int) : [optional] The version number of the proposed deal. int32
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

    # Contract declares AccountId and the Manager variant
    # Amazon-Ads-Manager-AccountId; marked with the canonical
    # Manager header the client sends.
    @sp_endpoint('/adsApi/v1/update/supplierProposedDeals', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def update_supplier_proposed_deals(self, **kwargs) -> ApiResponse:
        r"""
        update_supplier_proposed_deals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Update SupplierProposedDeals (operationId: UpdateSupplierProposedDeal)

        Update supplier proposed deal

        Request Body [Required]
            | **supplierProposedDeals** (list<SupplierProposedDealUpdate>) : [required] 1..10 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **creativeRequirements** (list<CreateSupplierProposedDealCreativeRequirement>) : [optional] Creative requirements for this proposed deal. For Amazon Media, a video duration is required when the supplier ad product lists creative durations. At submission the duration must match one of those durations in whole seconds, and a duration sent when the product lists none is rejected. For Netflix, a supplied inventory type or video duration is checked at create against those the supplier ad product lists. 0..49 items
                    | **creativeRequirement** (CreateSupplierProposedDealCreativeRequirements) : [required]
                        | oneOf **audioCreativeRequirements** (CreateAudioCreativeRequirements) : [required] Audio creative requirements.
                            | **durationMs** (int) : [optional] Required duration for audio creatives in milliseconds. int32
                        | oneOf **displayCreativeRequirements** (CreateDisplayCreativeRequirements) : [required] Display creative requirements.
                            | **size** (CreateSize) : [optional]
                                | **height** (int) : [required] The height of the creative placement. int32
                                | **width** (int) : [required] The width of the creative placement. int32
                        | oneOf **videoCreativeRequirements** (CreateVideoCreativeRequirements) : [required] Video creative requirements.
                            | **durationMs** (int) : [optional] Required duration for video creatives in milliseconds. int32
                            | **size** (CreateSize) : [optional]
                                | **height** (int) : [required] The height of the creative placement. int32
                                | **width** (int) : [required] The width of the creative placement. int32
                    | **inventoryType** (InventoryType) : [required] Enum [ AUDIO, DISPLAY, ONLINE_VIDEO, STANDARD_DISPLAY, STREAMING_TV, VIDEO ]
                    | **languages** (list<LanguageIso>) : [optional] Languages available for this creative requirement. Enum [ aa, ab, ae, af, ak, am, an, ar, as, av, ay, az, ba, be, bg, bh, bi, bm, bn, bo, br, bs, ca, ce, ch, co, cr, cs, cu, cv, cy, da, de, dv, dz, ee, el, en, eo, es, et, eu, fa, ff, fi, fj, fo, fr, fy, ga, gd, gl, gn, gu, gv, ha, he, hi, ho, hr, ht, hu, hy, hz, ia, id, ie, ig, ii, ik, io, is, it, iu, ja, jv, ka, kg, ki, kj, kk, kl, km, kn, ko, kr, ks, ku, kv, kw, ky, la, lb, lg, li, ln, lo, lt, lu, lv, mg, mh, mi, mk, ml, mn, mr, ms, mt, my, na, nb, nd, ne, ng, nl, nn, no, nr, nv, ny, oc, oj, om, or, os, pa, pi, pl, ps, pt, qu, rm, rn, ro, ru, rw, sa, sc, sd, se, sg, si, sk, sl, sm, sn, so, sq, sr, ss, st, su, sv, sw, ta, te, tg, th, ti, tk, tl, tn, to, tr, ts, tt, tw, ty, ug, uk, ur, uz, ve, vi, vo, wa, wo, xh, yi, yo, za, zh, zu ] 0..100 items
                | **dealName** (string) : [optional] The name of the deal. pattern ^[ -:<-z|]+$
                | **deliveryIntent** (UpdateDeliveryIntent) : [optional] Delivery control configuration for proposed deals.
                    | **frequencyCap** (UpdateFrequencyCap) : [optional] Frequency cap configuration.
                        | **frequencyCaps** (list<CreateFrequency>) : [optional] List of frequency caps for this deal. 0..49 items
                            | **eventCount** (int) : [optional] The number of events in a given frequency cap. range 1..500 int32
                            | **eventMaxCount** (int) : [required] The maximum number of times an EventType is served per user. For ADSP ad group, maximum supported value is 500. range 1..99000 int32
                            | **eventType** (EventType) : [optional] Enum [ IMPRESSION ]
                            | **extraFrequencyCapImpressionTypes** (list<ExtraFrequencyCapImpressionType>) : [optional] Add the additional types of impression to frequency cap. Default to empty list when not selected. Enum [ LinearTVImpression ] 0..10 items
                            | **frequencyTargetingSetting** (FrequencyTargetingSetting) : [required] Enum [ HOUSEHOLD, USER ]
                            | **timeCount** (int) : [optional] The value associated with the time and unit of time for this frequency cap. range 1..60 int32
                            | **timeUnit** (TimeUnit) : [optional] Enum [ DAYS, HOURS, MINUTES ]
                    | **goals** (UpdateDeliveryIntentGoals) : [optional] Goals configuration for delivery intent.
                        | **deliveryIntentGoalsExtension** (UpdateDeliveryIntentGoalsExtension) : [optional]
                            | oneOf **amazonPublisherCloudDeliveryIntentGoals** (UpdateAmazonPublisherCloudDeliveryIntentGoals) : [required] Amazon Publisher Cloud specific goals.
                                | **goals** (list<CreateAmazonPublisherServicesGoalDetails>) : [optional] List of goal details for APC. 0..49 items
                                    | **target** (int) : [optional] The target value for the goal. int32
                                    | **type** (AmazonPublisherServicesGoalTypes) : [required] AmazonPublisherServicesGoalTypes is an enum representing the goal types that are supported in AmazonPublisherService. ON_TARGET_REACH: On-target reach, the absolute number of people in your target audience that is being reached by a campaign. CLICK_THROUGH_RATE: Clickthrough rate, a ratio showing how often people who see your ad or free product listing end up clicking it. VIDEO_COMPLETION_RATE: Video Completion Rate, measures the percentage of viewers who watch a video ad all the way to the end. VIEW_THROUGH_RATE: View-Through Rate, measures how many viewers watch a video ad to completion. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ]
                                    | **unit** (AmazonPublisherServicesGoalTargetUnit) : [optional] Enum [ MILLICENT, PERCENTAGE ]
                            | oneOf **amazonPublisherDirectDeliveryIntentGoals** (UpdateAmazonPublisherDirectDeliveryIntentGoals) : [required] Amazon Publisher Direct specific goals.
                                | **goals** (list<CreateAmazonPublisherServicesGoalDetails>) : [optional] List of goal details for APD. 0..49 items
                                    | **target** (int) : [optional] The target value for the goal. int32
                                    | **type** (AmazonPublisherServicesGoalTypes) : [required] AmazonPublisherServicesGoalTypes is an enum representing the goal types that are supported in AmazonPublisherService. ON_TARGET_REACH: On-target reach, the absolute number of people in your target audience that is being reached by a campaign. CLICK_THROUGH_RATE: Clickthrough rate, a ratio showing how often people who see your ad or free product listing end up clicking it. VIDEO_COMPLETION_RATE: Video Completion Rate, measures the percentage of viewers who watch a video ad all the way to the end. VIEW_THROUGH_RATE: View-Through Rate, measures how many viewers watch a video ad to completion. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ]
                                    | **unit** (AmazonPublisherServicesGoalTargetUnit) : [optional] Enum [ MILLICENT, PERCENTAGE ]
                | **description** (string) : [optional] The description of the deal.
                | **endDateTime** (string) : [optional] The delivery end date. date-time
                | **notes** (list<CreateNotes>) : [optional] User provided notes for this proposed deal. 0..49 items
                    | **note** (string) : [required] The note content.
                    | **origin** (NoteOrigin) : [required] Enum [ BUYER, SUPPLIER ]
                | **startDateTime** (string) : [optional] The delivery start date. date-time
                | **state** (UpdateState) : [optional] The user defined state for the resource. For ADSP, campaign and ad group resources can only be created in the PAUSED state and must be updated to ENABLED to activate for delivery. Enum [ DRAFT, PROPOSED ]
                | **stateReason** (UpdateSupplierStateReason) : [optional] Additional context for a resource's lifecycle state.
                    | **archiveReason** (SupplierArchiveReason) : [optional] Enum [ CREATED_ACCIDENTALLY, CREATED_FOR_TESTING, DUPLICATE, NEGOTIATIONS_TERMINATED, NOT_DELIVERING, PROLONGED_PAUSE, UNDERDELIVERING ]
                    | **description** (string) : [optional] A free text description providing context for the state.
                | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination id for this deal.
                | **supplierProposalId** (string) : [optional] This proposed deal's associated proposal unique id. Only 15 proposed deals may be associated with a proposal. Optional on update, except required when state is set to PROPOSED.
                | **supplierProposedDealExtension** (UpdateSupplierProposedDealExtension) : [optional]
                    | oneOf **amazonMediaProposedDealExtension** (UpdateAmazonMediaProposedDealExtension) : [required] Amazon Media specific proposed deal attributes.
                        | **brandName** (string) : [optional] The brand name associated with the deals buyer. pattern ^[ -:<-z|]+$
                        | **productCategoryId** (list<string>) : [optional] A list of ADSP product categories. Only required for PG deals. 0..49 items
                | **supplierProposedDealId** (string) : [required] The unique identifier for the proposed deal.
                | **targeting** (list<CreateSupplierTargetGroup>) : [optional] Supplier targeting configuration. 0..49 items
                    | **groupDetails** (CreateSupplierGroupDetails) : [optional]
                        | oneOf **supplierLocationGroup** (CreateSupplierLocationGroup) : [required] Location group details for supplier.
                            | **onlyUseRealTimeLocation** (bool) : [optional] Only use real-time location for this group. Targeting customers based on home location may deliver when they travel and their real-time location is outside the targeted locations. This can lead to discrepancies with internal or external reports that validate location based on the real-time location. This setting may not be available to select if the selected supplier ad product requires using a specific value.
                    | **groupName** (string) : [required]
                    | **groupTargets** (list<CreateSupplierTarget>) : [required] 1..49 items
                        | **negative** (bool) : [optional] Indicates whether the target is negative or not. Negative targeting allows advertisers to provide intent where they do not want to show ads. Please ensure that the supplier for this target supports negative targeting before setting to true. If this field is not present, then negative is assumed to be false (meaning that a target is inclusive by default).
                        | **supplierTargetDetails** (CreateSupplierTargetDetails) : [required]
                            | oneOf **supplierAppTarget** (CreateSupplierAppTarget) : [required] Target based on a specified app ID.
                                | **groupId** (string) : [optional] The string identifying a group of apps. Only numbers formatted as strings are accepted (e.g. '1'). To add apps to a new group, choose any string not currently being used on this ad group. To add apps to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The app to target.
                            | oneOf **supplierAudienceAgeTarget** (CreateSupplierAudienceAgeTarget) : [required] Target based on a specified audience age ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience ages. Only numbers formatted as strings are accepted (e.g. '1'). To add audience ages to a new group, choose any string not currently being used on this ad group. To add audience ages to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience age to target.
                            | oneOf **supplierAudienceEducationTarget** (CreateSupplierAudienceEducationTarget) : [required] Target based on a specified audience education ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience educations. Only numbers formatted as strings are accepted (e.g. '1'). To add audience educations to a new group, choose any string not currently being used on this ad group. To add audience educations to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience education to target.
                            | oneOf **supplierAudienceGenderTarget** (CreateSupplierAudienceGenderTarget) : [required] Target based on a specified audience gender ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience genders. Only numbers formatted as strings are accepted (e.g. '1'). To add audience genders to a new group, choose any string not currently being used on this ad group. To add audience genders to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience gender to target.
                            | oneOf **supplierAudienceHomeownershipTarget** (CreateSupplierAudienceHomeownershipTarget) : [required] Target based on a specified audience homeownership ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience homeownerships. Only numbers formatted as strings are accepted (e.g. '1'). To add audience homeownerships to a new group, choose any string not currently being used on this ad group. To add audience homeownerships to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience homeownership to target.
                            | oneOf **supplierAudienceHouseholdCompositionTarget** (CreateSupplierAudienceHouseholdCompositionTarget) : [required] Target based on a specified audience household composition ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience household compositions. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household compositions to a new group, choose any string not currently being used on this ad group. To add audience household compositions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience household composition to target.
                            | oneOf **supplierAudienceHouseholdIncomeTarget** (CreateSupplierAudienceHouseholdIncomeTarget) : [required] Target based on a specified audience household income ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience household incomes. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household incomes to a new group, choose any string not currently being used on this ad group. To add audience household incomes to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience household income to target.
                            | oneOf **supplierAudienceInMarketTarget** (CreateSupplierAudienceInMarketTarget) : [required] Target based on a specified audience in-market ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience in-market segments. Only numbers formatted as strings are accepted (e.g. '1'). To add audience in-market segments to a new group, choose any string not currently being used on this ad group. To add audience in-market segments to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience in-market segment to target.
                            | oneOf **supplierAudienceInterestsTarget** (CreateSupplierAudienceInterestsTarget) : [required] Target based on a specified audience interest ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience interests. Only numbers formatted as strings are accepted (e.g. '1'). To add audience interests to a new group, choose any string not currently being used on this ad group. To add audience interests to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience interest to target.
                            | oneOf **supplierAudienceMaritalStatusTarget** (CreateSupplierAudienceMaritalStatusTarget) : [required] Target based on a specified audience marital status ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience marital statuses. Only numbers formatted as strings are accepted (e.g. '1'). To add audience marital statuses to a new group, choose any string not currently being used on this ad group. To add audience marital statuses to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience marital status to target.
                            | oneOf **supplierAudienceMoodTarget** (CreateSupplierAudienceMoodTarget) : [required] Target based on a specified audience mood ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience moods. Only numbers formatted as strings are accepted (e.g. '1'). To add audience moods to a new group, choose any string not currently being used on this ad group. To add audience moods to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience mood to target.
                            | oneOf **supplierAudienceSocioeconomicGroupTarget** (CreateSupplierAudienceSocioeconomicGroupTarget) : [required] Target based on a specified audience socioeconomic group ID.
                                | **groupId** (string) : [optional] The string identifying a group of audience socioeconomic groups. Only numbers formatted as strings are accepted (e.g. '1'). To add audience socioeconomic groups to a new group, choose any string not currently being used on this ad group. To add audience socioeconomic groups to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience socioeconomic group to target.
                            | oneOf **supplierAudienceTarget** (CreateSupplierAudienceTarget) : [required] Target based on a specified audience ID.
                                | **groupId** (string) : [optional] The string identifying a group of audiences. Only numbers formatted as strings are accepted (e.g. '1'). To add audiences to a new group, choose any string not currently being used on this ad group. To add audiences to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The audience to target.
                            | oneOf **supplierContentCategoryTarget** (CreateSupplierContentCategoryTarget) : [required] Target based on a specified content category ID.
                                | **groupId** (string) : [optional] The string identifying a group of content categories. Only numbers formatted as strings are accepted (e.g. '1'). To add content categories to a new group, choose any string not currently being used on this ad group. To add content categories to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The content category to target.
                            | oneOf **supplierContentGenreTarget** (CreateSupplierContentGenreTarget) : [required] Target based on a specified content genre ID.
                                | **groupId** (string) : [optional] The string identifying a group of content genres. Only numbers formatted as strings are accepted (e.g. '1'). To add content genres to a new group, choose any string not currently being used on this ad group. To add content genres to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The content genre to target.
                            | oneOf **supplierContentRatingTarget** (CreateSupplierContentRatingTarget) : [required] Target based on a specified content rating ID.
                                | **groupId** (string) : [optional] The string identifying a group of content ratings. Only numbers formatted as strings are accepted (e.g. '1'). To add content ratings to a new group, choose any string not currently being used on this ad group. To add content ratings to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The content rating to target.
                            | oneOf **supplierContentSensitiveCategoryTarget** (CreateSupplierContentSensitiveCategoryTarget) : [required] Target based on a specified content sensitive category ID.
                                | **groupId** (string) : [optional] The string identifying a group of content sensitive categories. Only numbers formatted as strings are accepted (e.g. '1'). To add content sensitive categories to a new group, choose any string not currently being used on this ad group. To add content sensitive categories to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The content sensitive category to target.
                            | oneOf **supplierDayPartDayTarget** (CreateSupplierDayPartDayTarget) : [required] Target based on a specified daypart day ID.
                                | **groupId** (string) : [optional] The string identifying a group of daypart days. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart days to a new group, choose any string not currently being used on this ad group. To add daypart days to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The daypart day to target.
                            | oneOf **supplierDayPartTarget** (CreateSupplierDayPartTarget) : [required] Supplier target based on time of day.
                                | **dayOfWeek** (DayOfWeek) : [required] Enum [ FRIDAY, MONDAY, SATURDAY, SUNDAY, THURSDAY, TUESDAY, WEDNESDAY ]
                                | **timeOfDay** (CreateTimeOfDay) : [required]
                                    | **endTime** (string) : [required] Selected end time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                    | **startTime** (string) : [required] Selected start time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                | **timeZoneType** (SupplierTargetingDaypartTimezoneType) : [optional] Enum [ DEAL, VIEWER ]
                            | oneOf **supplierDayPartTimeTarget** (CreateSupplierDayPartTimeTarget) : [required] Target based on a specified daypart time ID.
                                | **groupId** (string) : [optional] The string identifying a group of daypart times. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart times to a new group, choose any string not currently being used on this ad group. To add daypart times to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The daypart time to target.
                            | oneOf **supplierDeviceOperatingSystemTarget** (CreateSupplierDeviceOperatingSystemTarget) : [required] Target based on a specified device operating system ID.
                                | **groupId** (string) : [optional] The string identifying a group of device operating systems. Only numbers formatted as strings are accepted (e.g. '1'). To add device operating systems to a new group, choose any string not currently being used on this ad group. To add device operating systems to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The device operating system to target.
                            | oneOf **supplierDeviceTypeTarget** (CreateSupplierDeviceTypeTarget) : [required] Target based on a specified device type ID.
                                | **groupId** (string) : [optional] The string identifying a group of device types. Only numbers formatted as strings are accepted (e.g. '1'). To add device types to a new group, choose any string not currently being used on this ad group. To add device types to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The device type to target.
                            | oneOf **supplierLocationTarget** (CreateSupplierLocationTarget) : [required] Location target for supplier. Multiple locations can be used.
                                | **supplierTargetItemId** (string) : [required] The geo location values to target.
                            | oneOf **supplierPositionVideoTarget** (CreateSupplierPositionVideoTarget) : [required] Target based on a specified video position ID.
                                | **groupId** (string) : [optional] The string identifying a group of video positions. Only numbers formatted as strings are accepted (e.g. '1'). To add video positions to a new group, choose any string not currently being used on this ad group. To add video positions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                | **supplierTargetItemId** (string) : [required] The video position to target.
                        | **supplierTargetType** (SupplierTargetType) : [required] Enum [ APP, AUDIENCE, AUDIENCE_AGE, AUDIENCE_EDUCATION, AUDIENCE_GENDER, AUDIENCE_HOMEOWNERSHIP, AUDIENCE_HOUSEHOLD_COMPOSITION, AUDIENCE_HOUSEHOLD_INCOME, AUDIENCE_INTERESTS, AUDIENCE_IN_MARKET, AUDIENCE_MARITAL_STATUS, AUDIENCE_MOOD, AUDIENCE_SOCIOECONOMIC_GROUP, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_RATING, CONTENT_SENSITIVE_CATEGORY, DAYPART, DAYPART_DAY, DAYPART_TIME, DEVICE_OPERATING_SYSTEM, DEVICE_TYPE, LOCATION_CITY, LOCATION_COUNTRY, LOCATION_DESIGNATED_MARKET_AREA, LOCATION_METRO, LOCATION_POSTAL_CODE, LOCATION_REGION, POSITION_VIDEO ]
                    | **groupType** (SupplierGroupType) : [optional] Enum [ LOCATION ]
                | **terms** (UpdateAdvertisingDealTerms) : [optional] Terms for a deal. Supports PA & PD deals along with both spend-based guarantees (standard PG) and share-of-voice based guarantees (PG-SOV).
                    | **budget** (UpdateMonetaryBudget) : [optional]
                        | **currencyCode** (CurrencyCode) : [optional] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                        | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                        | **value** (float) : [optional] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                    | **guaranteed** (bool) : [optional] If true, deal is PG Deal.
                    | **impressions** (int) : [optional] Representing the number of impressions for the deal. If the deal is guaranteed, this number should be provided. If the deal is non-guaranteed, this can be used to indicate how many impressions can be expected for the deal (as guidance). int32
                    | **marketplaceDeal** (bool) : [optional] If true, deal is available to all Amazon DSP entities globally. Marketplace deals cannot be edited by individual buyers.
                    | **price** (UpdateAdvertisingDealPrice) : [optional]
                        | **currencyCode** (CurrencyCode) : [optional] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                        | **priceType** (AdvertisingDealPriceType) : [optional] Enum [ FIXED_CPM, FIXED_PRICE, FLAT_FEE, FLOOR_RATE ]
                        | **value** (float) : [optional] The monetary amount of the price in the given currency. double
                    | **shareOfVoicePercentage** (float) : [optional] Guaranteed Share-of-voice Percentage of the advertising deal. Used for SOV-based PG deals. Value must be > 0 and <= 100. Mutually exclusive with budget. double

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..14 int32
            | **success** (list<SupplierProposedDealMultiStatusSuccess>) : [optional] 0..10 items
                | **index** (int) : [required] range 0..9 int32
                | **supplierProposedDeal** (SupplierProposedDeal) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertiserAccountId** (string) : [optional] The ADSP advertiserId for this proposal. If advertiserId is null, then we treat it as manager account level proposal.
                    | **advertisingDealId** (string) : [optional] The ADSP deal id for this proposed deal. Does not get created until the deal is submitted.
                    | **countries** (list<CountryCode>) : [optional] The country for the proposed deal. Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 0..49 items
                    | **creationDateTime** (string) : [required] The date time that the proposed deal was created. date-time
                    | **creativeRequirements** (list<SupplierProposedDealCreativeRequirement>) : [optional] Creative requirements for this proposed deal. For Amazon Media, a video duration is required when the supplier ad product lists creative durations. At submission the duration must match one of those durations in whole seconds, and a duration sent when the product lists none is rejected. For Netflix, a supplied inventory type or video duration is checked at create against those the supplier ad product lists. 0..49 items
                        | **creativeRequirement** (SupplierProposedDealCreativeRequirements) : [required]
                            | oneOf **audioCreativeRequirements** (AudioCreativeRequirements) : [required] Audio creative requirements.
                                | **durationMs** (int) : [optional] Required duration for audio creatives in milliseconds. int32
                            | oneOf **displayCreativeRequirements** (DisplayCreativeRequirements) : [required] Display creative requirements.
                                | **size** (Size) : [optional]
                                    | **height** (int) : [required] The height of the creative placement. int32
                                    | **width** (int) : [required] The width of the creative placement. int32
                            | oneOf **videoCreativeRequirements** (VideoCreativeRequirements) : [required] Video creative requirements.
                                | **durationMs** (int) : [optional] Required duration for video creatives in milliseconds. int32
                                | **size** (Size) : [optional]
                                    | **height** (int) : [required] The height of the creative placement. int32
                                    | **width** (int) : [required] The width of the creative placement. int32
                        | **inventoryType** (InventoryType) : [required] Enum [ AUDIO, DISPLAY, ONLINE_VIDEO, STANDARD_DISPLAY, STREAMING_TV, VIDEO ]
                        | **languages** (list<LanguageIso>) : [optional] Languages available for this creative requirement. Enum [ aa, ab, ae, af, ak, am, an, ar, as, av, ay, az, ba, be, bg, bh, bi, bm, bn, bo, br, bs, ca, ce, ch, co, cr, cs, cu, cv, cy, da, de, dv, dz, ee, el, en, eo, es, et, eu, fa, ff, fi, fj, fo, fr, fy, ga, gd, gl, gn, gu, gv, ha, he, hi, ho, hr, ht, hu, hy, hz, ia, id, ie, ig, ii, ik, io, is, it, iu, ja, jv, ka, kg, ki, kj, kk, kl, km, kn, ko, kr, ks, ku, kv, kw, ky, la, lb, lg, li, ln, lo, lt, lu, lv, mg, mh, mi, mk, ml, mn, mr, ms, mt, my, na, nb, nd, ne, ng, nl, nn, no, nr, nv, ny, oc, oj, om, or, os, pa, pi, pl, ps, pt, qu, rm, rn, ro, ru, rw, sa, sc, sd, se, sg, si, sk, sl, sm, sn, so, sq, sr, ss, st, su, sv, sw, ta, te, tg, th, ti, tk, tl, tn, to, tr, ts, tt, tw, ty, ug, uk, ur, uz, ve, vi, vo, wa, wo, xh, yi, yo, za, zh, zu ] 0..100 items
                    | **dealName** (string) : [required] The name of the deal. pattern ^[ -:<-z|]+$
                    | **dealStatus** (SupplierProposedDealStatus) : [required] Enum [ APPROVED, APPROVED_CURRENT, APPROVED_PENDING_REGISTRATION, CANCELLED, COUNTER_DRAFT, DRAFT, DRAFT_REVISION, ERROR, PENDING, REJECTED, REJECTED_REVISED, REVISED, REVISION_APPROVED_PENDING_REGISTRATION, SELLER_RESPONDED, SUBMITTED, SUBMITTED_REVISION, SUBMITTED_TERMINATE, TERMINATED, TERMINATED_PENDING_REGISTRATION ]
                    | **dealType** (AdvertisingDealType) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED, SHARE_OF_VOICE ]
                    | **deliveryIntent** (DeliveryIntent) : [optional] Delivery control configuration for proposed deals.
                        | **frequencyCap** (FrequencyCap) : [optional] Frequency cap configuration.
                            | **frequencyCaps** (list<Frequency>) : [optional] List of frequency caps for this deal. 0..49 items
                                | **eventCount** (int) : [optional] The number of events in a given frequency cap. range 1..500 int32
                                | **eventMaxCount** (int) : [required] The maximum number of times an EventType is served per user. For ADSP ad group, maximum supported value is 500. range 1..99000 int32
                                | **eventType** (EventType) : [optional] Enum [ IMPRESSION ]
                                | **extraFrequencyCapImpressionTypes** (list<ExtraFrequencyCapImpressionType>) : [optional] Add the additional types of impression to frequency cap. Default to empty list when not selected. Enum [ LinearTVImpression ] 0..10 items
                                | **frequencyTargetingSetting** (FrequencyTargetingSetting) : [required] Enum [ HOUSEHOLD, USER ]
                                | **timeCount** (int) : [optional] The value associated with the time and unit of time for this frequency cap. range 1..60 int32
                                | **timeUnit** (TimeUnit) : [optional] Enum [ DAYS, HOURS, MINUTES ]
                        | **goals** (DeliveryIntentGoals) : [optional] Goals configuration for delivery intent.
                            | **deliveryIntentGoalsExtension** (DeliveryIntentGoalsExtension) : [required]
                                | oneOf **amazonPublisherCloudDeliveryIntentGoals** (AmazonPublisherCloudDeliveryIntentGoals) : [required] Amazon Publisher Cloud specific goals.
                                    | **goals** (list<AmazonPublisherServicesGoalDetails>) : [optional] List of goal details for APC. 0..49 items
                                        | **target** (int) : [optional] The target value for the goal. int32
                                        | **type** (AmazonPublisherServicesGoalTypes) : [required] AmazonPublisherServicesGoalTypes is an enum representing the goal types that are supported in AmazonPublisherService. ON_TARGET_REACH: On-target reach, the absolute number of people in your target audience that is being reached by a campaign. CLICK_THROUGH_RATE: Clickthrough rate, a ratio showing how often people who see your ad or free product listing end up clicking it. VIDEO_COMPLETION_RATE: Video Completion Rate, measures the percentage of viewers who watch a video ad all the way to the end. VIEW_THROUGH_RATE: View-Through Rate, measures how many viewers watch a video ad to completion. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ]
                                        | **unit** (AmazonPublisherServicesGoalTargetUnit) : [optional] Enum [ MILLICENT, PERCENTAGE ]
                                | oneOf **amazonPublisherDirectDeliveryIntentGoals** (AmazonPublisherDirectDeliveryIntentGoals) : [required] Amazon Publisher Direct specific goals.
                                    | **goals** (list<AmazonPublisherServicesGoalDetails>) : [optional] List of goal details for APD. 0..49 items
                                        | **target** (int) : [optional] The target value for the goal. int32
                                        | **type** (AmazonPublisherServicesGoalTypes) : [required] AmazonPublisherServicesGoalTypes is an enum representing the goal types that are supported in AmazonPublisherService. ON_TARGET_REACH: On-target reach, the absolute number of people in your target audience that is being reached by a campaign. CLICK_THROUGH_RATE: Clickthrough rate, a ratio showing how often people who see your ad or free product listing end up clicking it. VIDEO_COMPLETION_RATE: Video Completion Rate, measures the percentage of viewers who watch a video ad all the way to the end. VIEW_THROUGH_RATE: View-Through Rate, measures how many viewers watch a video ad to completion. Enum [ CLICK_THROUGH_RATE, ON_TARGET_REACH, VIDEO_COMPLETION_RATE, VIEW_THROUGH_RATE ]
                                        | **unit** (AmazonPublisherServicesGoalTargetUnit) : [optional] Enum [ MILLICENT, PERCENTAGE ]
                    | **description** (string) : [optional] The description of the deal.
                    | **endDateTime** (string) : [required] The delivery end date. date-time
                    | **externalDealId** (string) : [optional] The supplier's deal id for this proposed deal. Does not get created until the deal is submitted.
                    | **forecast** (ForecastSummary) : [optional]
                        | oneOf **impressionsForecastSummary** (ImpressionsForecastSummary) : [required] Forecast summary for impressions.
                            | **availableImpressions** (int) : [required] The total impressions available for purchase. range 0..9223372036854776000 int64
                    | **lastUpdatedDateTime** (string) : [required] The date time that the proposed deal was last updated. date-time
                    | **notes** (list<Notes>) : [optional] User provided notes for this proposed deal. 0..49 items
                        | **note** (string) : [required] The note content.
                        | **origin** (NoteOrigin) : [required] Enum [ BUYER, SUPPLIER ]
                    | **startDateTime** (string) : [required] The delivery start date. date-time
                    | **state** (State) : [optional] The user defined state for the resource. For ADSP, campaign and ad group resources can only be created in the PAUSED state and must be updated to ENABLED to activate for delivery. Enum [ ARCHIVED, DRAFT, PROPOSED ]
                    | **stateReason** (SupplierStateReason) : [optional] Additional context for a resource's lifecycle state.
                        | **archiveReason** (SupplierArchiveReason) : [optional] Enum [ CREATED_ACCIDENTALLY, CREATED_FOR_TESTING, DUPLICATE, NEGOTIATIONS_TERMINATED, NOT_DELIVERING, PROLONGED_PAUSE, UNDERDELIVERING ]
                        | **description** (string) : [optional] A free text description providing context for the state.
                    | **submissionFailure** (SubmissionFailure) : [optional] Information about submission failure.
                        | **failures** (list<SubmissionFailureField>) : [optional] List of submission failure details. 0..49 items
                            | **code** (string) : [optional] The failure code.
                            | **message** (string) : [optional] The failure message.
                        | **traceId** (string) : [optional] Trace identifier for the submission failure.
                    | **supplierAdProductId** (string) : [optional] The supplier ad product unique identifier. Required when creating Amazon Media, Amazon Publisher Direct, Amazon Publisher Cloud and Netflix proposed deals.
                    | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination id for this deal.
                    | **supplierProposalId** (string) : [required] This proposed deal's associated proposal unique id. Only 15 proposed deals may be associated with a proposal. Optional on update, except required when state is set to PROPOSED.
                    | **supplierProposedDealExtension** (SupplierProposedDealExtension) : [required]
                        | oneOf **amazonMediaProposedDealExtension** (AmazonMediaProposedDealExtension) : [required] Amazon Media specific proposed deal attributes.
                            | **brandName** (string) : [optional] The brand name associated with the deals buyer. pattern ^[ -:<-z|]+$
                            | **productCategoryId** (list<string>) : [optional] A list of ADSP product categories. Only required for PG deals. 0..49 items
                    | **supplierProposedDealId** (string) : [required] The unique identifier for the proposed deal.
                    | **supplierProposedDealType** (SupplierProposedDealType) : [optional] Enum [ AMAZON_MEDIA ]
                    | **supplierPublisherId** (list<string>) : [optional] The publisher ids associated with this proposed deal. 0..49 items
                    | **targeting** (list<SupplierTargetGroup>) : [optional] Supplier targeting configuration. 0..49 items
                        | **groupDetails** (SupplierGroupDetails) : [optional]
                            | oneOf **supplierLocationGroup** (SupplierLocationGroup) : [required] Location group details for supplier.
                                | **onlyUseRealTimeLocation** (bool) : [optional] Only use real-time location for this group. Targeting customers based on home location may deliver when they travel and their real-time location is outside the targeted locations. This can lead to discrepancies with internal or external reports that validate location based on the real-time location. This setting may not be available to select if the selected supplier ad product requires using a specific value.
                        | **groupName** (string) : [required]
                        | **groupTargets** (list<SupplierTarget>) : [required] 1..49 items
                            | **negative** (bool) : [optional] Indicates whether the target is negative or not. Negative targeting allows advertisers to provide intent where they do not want to show ads. Please ensure that the supplier for this target supports negative targeting before setting to true. If this field is not present, then negative is assumed to be false (meaning that a target is inclusive by default).
                            | **supplierTargetDetails** (SupplierTargetDetails) : [required]
                                | oneOf **supplierAppTarget** (SupplierAppTarget) : [required] Target based on a specified app ID.
                                    | **groupId** (string) : [optional] The string identifying a group of apps. Only numbers formatted as strings are accepted (e.g. '1'). To add apps to a new group, choose any string not currently being used on this ad group. To add apps to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The app to target.
                                | oneOf **supplierAudienceAgeTarget** (SupplierAudienceAgeTarget) : [required] Target based on a specified audience age ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience ages. Only numbers formatted as strings are accepted (e.g. '1'). To add audience ages to a new group, choose any string not currently being used on this ad group. To add audience ages to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience age to target.
                                | oneOf **supplierAudienceEducationTarget** (SupplierAudienceEducationTarget) : [required] Target based on a specified audience education ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience educations. Only numbers formatted as strings are accepted (e.g. '1'). To add audience educations to a new group, choose any string not currently being used on this ad group. To add audience educations to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience education to target.
                                | oneOf **supplierAudienceGenderTarget** (SupplierAudienceGenderTarget) : [required] Target based on a specified audience gender ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience genders. Only numbers formatted as strings are accepted (e.g. '1'). To add audience genders to a new group, choose any string not currently being used on this ad group. To add audience genders to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience gender to target.
                                | oneOf **supplierAudienceHomeownershipTarget** (SupplierAudienceHomeownershipTarget) : [required] Target based on a specified audience homeownership ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience homeownerships. Only numbers formatted as strings are accepted (e.g. '1'). To add audience homeownerships to a new group, choose any string not currently being used on this ad group. To add audience homeownerships to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience homeownership to target.
                                | oneOf **supplierAudienceHouseholdCompositionTarget** (SupplierAudienceHouseholdCompositionTarget) : [required] Target based on a specified audience household composition ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience household compositions. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household compositions to a new group, choose any string not currently being used on this ad group. To add audience household compositions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience household composition to target.
                                | oneOf **supplierAudienceHouseholdIncomeTarget** (SupplierAudienceHouseholdIncomeTarget) : [required] Target based on a specified audience household income ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience household incomes. Only numbers formatted as strings are accepted (e.g. '1'). To add audience household incomes to a new group, choose any string not currently being used on this ad group. To add audience household incomes to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience household income to target.
                                | oneOf **supplierAudienceInMarketTarget** (SupplierAudienceInMarketTarget) : [required] Target based on a specified audience in-market ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience in-market segments. Only numbers formatted as strings are accepted (e.g. '1'). To add audience in-market segments to a new group, choose any string not currently being used on this ad group. To add audience in-market segments to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience in-market segment to target.
                                | oneOf **supplierAudienceInterestsTarget** (SupplierAudienceInterestsTarget) : [required] Target based on a specified audience interest ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience interests. Only numbers formatted as strings are accepted (e.g. '1'). To add audience interests to a new group, choose any string not currently being used on this ad group. To add audience interests to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience interest to target.
                                | oneOf **supplierAudienceMaritalStatusTarget** (SupplierAudienceMaritalStatusTarget) : [required] Target based on a specified audience marital status ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience marital statuses. Only numbers formatted as strings are accepted (e.g. '1'). To add audience marital statuses to a new group, choose any string not currently being used on this ad group. To add audience marital statuses to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience marital status to target.
                                | oneOf **supplierAudienceMoodTarget** (SupplierAudienceMoodTarget) : [required] Target based on a specified audience mood ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience moods. Only numbers formatted as strings are accepted (e.g. '1'). To add audience moods to a new group, choose any string not currently being used on this ad group. To add audience moods to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience mood to target.
                                | oneOf **supplierAudienceSocioeconomicGroupTarget** (SupplierAudienceSocioeconomicGroupTarget) : [required] Target based on a specified audience socioeconomic group ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audience socioeconomic groups. Only numbers formatted as strings are accepted (e.g. '1'). To add audience socioeconomic groups to a new group, choose any string not currently being used on this ad group. To add audience socioeconomic groups to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience socioeconomic group to target.
                                | oneOf **supplierAudienceTarget** (SupplierAudienceTarget) : [required] Target based on a specified audience ID.
                                    | **groupId** (string) : [optional] The string identifying a group of audiences. Only numbers formatted as strings are accepted (e.g. '1'). To add audiences to a new group, choose any string not currently being used on this ad group. To add audiences to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The audience to target.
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
                                | oneOf **supplierDayPartDayTarget** (SupplierDayPartDayTarget) : [required] Target based on a specified daypart day ID.
                                    | **groupId** (string) : [optional] The string identifying a group of daypart days. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart days to a new group, choose any string not currently being used on this ad group. To add daypart days to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The daypart day to target.
                                | oneOf **supplierDayPartTarget** (SupplierDayPartTarget) : [required] Supplier target based on time of day.
                                    | **dayOfWeek** (DayOfWeek) : [required] Enum [ FRIDAY, MONDAY, SATURDAY, SUNDAY, THURSDAY, TUESDAY, WEDNESDAY ]
                                    | **timeOfDay** (TimeOfDay) : [required]
                                        | **endTime** (string) : [required] Selected end time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                        | **startTime** (string) : [required] Selected start time. pattern ^([01][0-9]|2[0-3]):[0-5][0-9]Z$
                                    | **timeZoneType** (SupplierTargetingDaypartTimezoneType) : [optional] Enum [ DEAL, VIEWER ]
                                | oneOf **supplierDayPartTimeTarget** (SupplierDayPartTimeTarget) : [required] Target based on a specified daypart time ID.
                                    | **groupId** (string) : [optional] The string identifying a group of daypart times. Only numbers formatted as strings are accepted (e.g. '1'). To add daypart times to a new group, choose any string not currently being used on this ad group. To add daypart times to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The daypart time to target.
                                | oneOf **supplierDeviceOperatingSystemTarget** (SupplierDeviceOperatingSystemTarget) : [required] Target based on a specified device operating system ID.
                                    | **groupId** (string) : [optional] The string identifying a group of device operating systems. Only numbers formatted as strings are accepted (e.g. '1'). To add device operating systems to a new group, choose any string not currently being used on this ad group. To add device operating systems to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The device operating system to target.
                                | oneOf **supplierDeviceTypeTarget** (SupplierDeviceTypeTarget) : [required] Target based on a specified device type ID.
                                    | **groupId** (string) : [optional] The string identifying a group of device types. Only numbers formatted as strings are accepted (e.g. '1'). To add device types to a new group, choose any string not currently being used on this ad group. To add device types to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The device type to target.
                                | oneOf **supplierLocationTarget** (SupplierLocationTarget) : [required] Location target for supplier. Multiple locations can be used.
                                    | **supplierTargetItemId** (string) : [required] The geo location values to target.
                                | oneOf **supplierPositionVideoTarget** (SupplierPositionVideoTarget) : [required] Target based on a specified video position ID.
                                    | **groupId** (string) : [optional] The string identifying a group of video positions. Only numbers formatted as strings are accepted (e.g. '1'). To add video positions to a new group, choose any string not currently being used on this ad group. To add video positions to an existing group, use the existing groupId from this ad group. You may specify up to 10 include groups and 1 exclude group. Targets may share groupIds with other targets. Please refer to a supplier's SupplierTargetDefinition to review what targets may share groups.
                                    | **supplierTargetItemId** (string) : [required] The video position to target.
                            | **supplierTargetType** (SupplierTargetType) : [required] Enum [ APP, AUDIENCE, AUDIENCE_AGE, AUDIENCE_EDUCATION, AUDIENCE_GENDER, AUDIENCE_HOMEOWNERSHIP, AUDIENCE_HOUSEHOLD_COMPOSITION, AUDIENCE_HOUSEHOLD_INCOME, AUDIENCE_INTERESTS, AUDIENCE_IN_MARKET, AUDIENCE_MARITAL_STATUS, AUDIENCE_MOOD, AUDIENCE_SOCIOECONOMIC_GROUP, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_RATING, CONTENT_SENSITIVE_CATEGORY, DAYPART, DAYPART_DAY, DAYPART_TIME, DEVICE_OPERATING_SYSTEM, DEVICE_TYPE, LOCATION_CITY, LOCATION_COUNTRY, LOCATION_DESIGNATED_MARKET_AREA, LOCATION_METRO, LOCATION_POSTAL_CODE, LOCATION_REGION, POSITION_VIDEO ]
                        | **groupType** (SupplierGroupType) : [optional] Enum [ LOCATION ]
                    | **terms** (AdvertisingDealTerms) : [required] Terms for a deal. Supports PA & PD deals along with both spend-based guarantees (standard PG) and share-of-voice based guarantees (PG-SOV).
                        | **budget** (MonetaryBudget) : [optional]
                            | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                            | **ruleValue** (float) : [optional] The monetary amount of the budget when a budget rule is applied. double
                            | **value** (float) : [required] The monetary amount of the budget cap in the given currency. For DSP, the currency is AdvertiserAccount.currencyCode if set, otherwise the country's default currency; for global campaigns and ad groups it is resolved per country, with no currency conversion. double
                        | **guaranteed** (bool) : [required] If true, deal is PG Deal.
                        | **impressions** (int) : [optional] Representing the number of impressions for the deal. If the deal is guaranteed, this number should be provided. If the deal is non-guaranteed, this can be used to indicate how many impressions can be expected for the deal (as guidance). int32
                        | **marketplaceDeal** (bool) : [required] If true, deal is available to all Amazon DSP entities globally. Marketplace deals cannot be edited by individual buyers.
                        | **price** (AdvertisingDealPrice) : [required]
                            | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, CHF, EUR, GBP, INR, JPY, KRW, MXN, SAR, SEK, TRY, USD ]
                            | **priceType** (AdvertisingDealPriceType) : [required] Enum [ FIXED_CPM, FIXED_PRICE, FLAT_FEE, FLOOR_RATE ]
                            | **value** (float) : [required] The monetary amount of the price in the given currency. double
                        | **shareOfVoicePercentage** (float) : [optional] Guaranteed Share-of-voice Percentage of the advertising deal. Used for SOV-based PG deals. Value must be > 0 and <= 100. Mutually exclusive with budget. double
                    | **version** (int) : [optional] The version number of the proposed deal. int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            inventory_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
