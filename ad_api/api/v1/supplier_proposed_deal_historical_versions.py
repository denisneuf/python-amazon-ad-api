from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class SupplierProposedDealHistoricalVersions(Client):
    r"""
    SupplierProposedDealHistoricalVersions(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified SupplierProposedDealHistoricalVersions endpoints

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
    @sp_endpoint('/adsApi/v1/query/supplierProposedDealHistoricalVersions', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def query_supplier_proposed_deal_historical_versions(self, **kwargs) -> ApiResponse:
        r"""
        query_supplier_proposed_deal_historical_versions(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query SupplierProposedDealHistoricalVersions (operationId: QuerySupplierProposedDealHistoricalVersion)

        Query supplier proposed deal historical versions

        Request Body [Required]
            | **adProductFilter** (SupplierProposedDealHistoricalVersionAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] Enum [ AMAZON_DSP ] 1..1 items
            | **maxResults** (int) : [optional] default 50 range 1..100 int32
            | **nextToken** (string) : [optional]
            | **supplierProposalDestinationIdFilter** (SupplierProposedDealHistoricalVersionSupplierProposalDestinationIdFilter) : [required]
                | **include** (list<string>) : [required] 1..1 items
            | **supplierProposedDealIdFilter** (SupplierProposedDealHistoricalVersionSupplierProposedDealIdFilter) : [required]
                | **include** (list<string>) : [required] 1..1 items

        Returns
            ApiResponse (200)

            | **nextToken** (string) : [optional]
            | **supplierProposedDealHistoricalVersions** (list<SupplierProposedDealHistoricalVersion>) : [optional] 0..100 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertiserAccountId** (string) : [optional] The ADSP advertiserId for this proposal. If advertiserId is null, then we treat it as manager account level proposal.
                | **advertisingDealId** (string) : [optional] The ADSP deal id for this proposed deal.
                | **countries** (list<CountryCode>) : [optional] The country for the proposed deal. Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 0..49 items
                | **creationDateTime** (string) : [required] The date time that the proposed deal was created. date-time
                | **creativeRequirements** (list<SupplierProposedDealCreativeRequirement>) : [optional] Creative requirements for this proposed deal. 0..49 items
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
                | **dealName** (string) : [required] The name of the deal. pattern ^[ -:<-z|]+$
                | **dealStatus** (SupplierProposedDealStatus) : [required] Enum [ APPROVED, APPROVED_CURRENT, APPROVED_PENDING_REGISTRATION, CANCELLED, COUNTER_DRAFT, DRAFT, DRAFT_REVISION, ERROR, PENDING, REJECTED, REJECTED_REVISED, REVISED, REVISION_APPROVED_PENDING_REGISTRATION, SELLER_RESPONDED, SUBMITTED, SUBMITTED_REVISION, SUBMITTED_TERMINATE, TERMINATED, TERMINATED_PENDING_REGISTRATION ]
                | **dealType** (AdvertisingDealType) : [required] Enum [ PREFERRED, PRIVATE_AUCTION, PROGRAMMATIC_GUARANTEED, SHARE_OF_VOICE ]
                | **description** (string) : [optional] The description of the deal.
                | **endDateTime** (string) : [required] The delivery end date. date-time
                | **externalDealId** (string) : [optional] The supplier's deal id for this proposed deal.
                | **isBuyerApproved** (bool) : [optional] Whether the buyer has approved the proposed deal.
                | **isSupplierApproved** (bool) : [optional] Whether the seller has approved the proposed deal.
                | **lastUpdatedDateTime** (string) : [required] The date time that the proposed deal was last updated. date-time
                | **notes** (list<Notes>) : [optional] User provided notes for this proposed deal. 0..49 items
                    | **note** (string) : [required] The note content.
                    | **origin** (NoteOrigin) : [required] Enum [ BUYER, SUPPLIER ]
                | **proposalVersion** (int) : [optional] The supplier_proposal version corresponding to this proposed deal version. int32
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
                | **supplierAdProductId** (string) : [optional] The supplier ad product unique identifier.
                | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination id for this deal.
                | **supplierProposalId** (string) : [required] This proposed deal's associated supplier_proposal unique id.
                | **supplierProposedDealExtension** (SupplierProposedDealExtension) : [required]
                    | oneOf **amazonMediaProposedDealExtension** (AmazonMediaProposedDealExtension) : [required] Amazon Media specific proposed deal attributes.
                        | **brandName** (string) : [optional] The brand name associated with the deals buyer. pattern ^[ -:<-z|]+$
                        | **productCategoryId** (list<string>) : [optional] A list of ADSP product categories. Only required for PG deals. 0..49 items
                | **supplierProposedDealHistoricalVersionId** (SupplierProposedDealHistoricalVersionIdentifier) : [required] Composite identifier for proposed deal historical version.
                    | **supplierProposedDealId** (string) : [required] The proposed deal identifier.
                    | **version** (int) : [required] The version number of the proposed deal. int32
                | **supplierProposedDealType** (SupplierProposedDealType) : [optional] Enum [ AMAZON_MEDIA ]
                | **targeting** (list<SupplierTargetGroup>) : [optional] Supplier targeting configuration. 0..49 items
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
