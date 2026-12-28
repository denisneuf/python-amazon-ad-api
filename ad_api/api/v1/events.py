from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class Events(Client):
    r"""
    Events(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified Events endpoints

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
    @sp_endpoint('/adsApi/v1/create/events', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def create_events(self, **kwargs) -> ApiResponse:
        r"""
        create_events(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create Events (operationId: CreateEvent)

        Create Event Data

        Request Body [Required]
            | **events** (list<EventCreate>) : [required] 1..500 items
                | **consent** (CreateConsent) : [optional] Describes consent given by the user associated with the conversion event to have their data used for advertising purposes. For EU advertisers, it is required to provide one of geo, amazonConsent, tcf, or gpp.
                    | **amazonConsent** (CreateAmazonConsentFormat) : [optional] Captures information as to whether a user has consented to their data being used for advertising purposes.
                        | **amznAdStorage** (ConsentStatus) : [optional] Enum [ DENIED, GRANTED ]
                        | **amznUserData** (ConsentStatus) : [required] Enum [ DENIED, GRANTED ]
                    | **geo** (CreateGeographicConsentData) : [optional] Captures the user's geographic information for purposes of consent checking.
                        | **ipAddress** (string) : [required] IP address of the user associated with the conversion event.
                    | **gpp** (string) : [optional] An encoded Global Privacy Platform (GPP) string describing what the user has consented to. This string encapsulates user privacy preferences and consent information in a compact format.
                    | **tcf** (string) : [optional] An encoded Transparency and Consent Framework (TCF) string describing what the user has consented to. This string contains information about user consent choices in a compressed format.
                | **countryCode** (CountryCode) : [required] Enum [ AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, AU, AW, AX, AZ, BA, BB, BD, BE, BF, BG, BH, BI, BJ, BL, BM, BN, BO, BQ, BR, BS, BT, BV, BW, BY, BZ, CA, CC, CD, CF, CG, CH, CI, CK, CL, CM, CN, CO, CR, CU, CV, CW, CX, CY, CZ, DE, DJ, DK, DM, DO, DZ, EC, EE, EG, EH, ER, ES, ET, FI, FJ, FK, FM, FO, FR, GA, GB, GD, GE, GF, GG, GH, GI, GL, GM, GN, GP, GQ, GR, GS, GT, GU, GW, GY, HK, HM, HN, HR, HT, HU, ID, IE, IL, IM, IN, IO, IQ, IR, IS, IT, JE, JM, JO, JP, KE, KG, KH, KI, KM, KN, KP, KR, KW, KY, KZ, LA, LB, LC, LI, LK, LR, LS, LT, LU, LV, LY, MA, MC, MD, ME, MF, MG, MH, MK, ML, MM, MN, MO, MP, MQ, MR, MS, MT, MU, MV, MW, MX, MY, MZ, NA, NC, NE, NF, NG, NI, NL, NO, NP, NR, NU, NZ, OM, PA, PE, PF, PG, PH, PK, PL, PM, PN, PR, PS, PT, PW, PY, QA, RE, RO, RS, RU, RW, SA, SB, SC, SD, SE, SG, SH, SI, SJ, SK, SL, SM, SN, SO, SR, SS, ST, SV, SX, SY, SZ, TC, TD, TF, TG, TH, TJ, TK, TL, TM, TN, TO, TR, TT, TV, TW, TZ, UA, UG, UM, US, UY, UZ, VA, VC, VE, VG, VI, VN, VU, WF, WS, YE, YT, ZA, ZM, ZW, ZZ ]
                | **currencyCode** (CurrencyCode) : [optional] Enum [ AED, AUD, BRL, CAD, CNY, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, SAR, SEK, SGD, TRY, USD ]
                | **customData** (list<CreateCustomData>) : [optional] Custom data associated with the event. By default, an event can have up to 13 custom attributes. To send up to 50, or to use names of your own beyond Amazon Marketing Cloud (AMC), your account must be allowlisted; contact your Amazon Ads account team. 0..50 items
                    | **dataType** (DataType) : [optional] Enum [ INTEGER, STRING, TIMESTAMP ]
                    | **name** (string) : [required] Name of the custom attribute. Only letters, numbers and the underscore character are allowed. password
                    | **value** (string) : [required] Value of the custom attribute. Only letters, numbers and the underscore character are allowed. password
                | **dataProcessingOptions** (CreateDataProcessingOptions) : [optional] A list of data processing options.
                    | **options** (DataProcessingOption) : [optional] Enum [ LIMITED_DATA_USE ]
                | **deviceInfo** (CreateDeviceInfo) : [optional] Device information associated with the conversion event.
                    | **userAgent** (string) : [optional] Raw user agent string from the browser or app at the time of the event. Max 512 characters.
                | **eventDescription** (CreateEventDescription) : [required] The composite key that uniquely identifies an event.
                    | **conversionType** (ConversionType) : [required] Enum [ ADD_TO_SHOPPING_CART, APPLICATION, CHECKOUT, CONTACT, LEAD, MOBILE_APP_FIRST_START, OFF_AMAZON_PURCHASES, OTHER, PAGE_VIEW, SEARCH, SIGN_UP, SUBSCRIBE ]
                    | **dataSetName** (string) : [optional] Event DataSet name to which this event should be added to.
                    | **eventIngestionMethod** (EventIngestionMethod) : [required] Enum [ SERVER_TO_SERVER ]
                    | **eventSource** (EventSource) : [required] Enum [ ANDROID, FIRE_TV, IOS, OFFLINE, WEBSITE ]
                    | **name** (string) : [required] The name of the imported event.
                | **eventId** (string) : [optional] The client specified id for the event. For events with the same eventId only the latest event will be kept.
                | **eventTime** (string) : [required] The reported timestamp of when the event occurred. date-time
                | **matchKeys** (list<CreateMatchKey>) : [required] Array representing the user and device identifier types/values to be used for attribution to traffic events. Match key value must be normalized and hashed, except for MAID, RAMP_ID, MATCH_ID, REAL_ID, MERKLE_ID, KANTAR_ID, FIP, and AREF_TOKEN. ADID, IDFA, or FIREADID can be passed into the MAID field for mobile identifiers. 1..15 items
                    | **type** (MatchKeyType) : [required] Enum [ ADDRESS, AREF_TOKEN, CITY, EMAIL, FIP, FIRST_NAME, KANTAR_ID, LAST_NAME, MAID, MATCH_ID, MERKLE_ID, PHONE, POSTAL, RAMP_ID, REAL_ID, STATE ]
                    | **values** (list<string>) : [required] Identifier value of the customer who performed the event. SHA-256 hashed for PII-based keys; raw value for REAL_ID, MERKLE_ID, KANTAR_ID, FIP, and AREF_TOKEN. 1..1 items
                | **unitsSold** (int) : [optional] The number of items purchased. Only applicable for OFF_AMAZON_PURCHASES event type. If not provided on the event, a default of 1 will be applied. int32
                | **value** (float) : [optional] Represents value of the event. For OFF_AMAZON_PURCHASES conversionType, represents monetary value (min 0, max 2 decimals). For other conversionTypes, represents non-monetary value on your chosen scale (can be negative, max 2 decimals). Uses template default if not provided. double

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..500 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, CONTENT_TOO_LARGE, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..499 int32
            | **success** (list<EventMultiStatusSuccess>) : [optional] 0..500 items
                | **event** (Event) : [required]
                    | **consent** (Consent) : [optional] Describes consent given by the user associated with the conversion event to have their data used for advertising purposes. For EU advertisers, it is required to provide one of geo, amazonConsent, tcf, or gpp.
                        | **amazonConsent** (AmazonConsentFormat) : [optional] Captures information as to whether a user has consented to their data being used for advertising purposes.
                            | **amznAdStorage** (ConsentStatus) : [optional] Enum [ DENIED, GRANTED ]
                            | **amznUserData** (ConsentStatus) : [required] Enum [ DENIED, GRANTED ]
                        | **geo** (GeographicConsentData) : [optional] Captures the user's geographic information for purposes of consent checking.
                            | **ipAddress** (string) : [required] IP address of the user associated with the conversion event.
                        | **gpp** (string) : [optional] An encoded Global Privacy Platform (GPP) string describing what the user has consented to. This string encapsulates user privacy preferences and consent information in a compact format.
                        | **tcf** (string) : [optional] An encoded Transparency and Consent Framework (TCF) string describing what the user has consented to. This string contains information about user consent choices in a compressed format.
                    | **countryCode** (CountryCode) : [required] Enum [ AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, AU, AW, AX, AZ, BA, BB, BD, BE, BF, BG, BH, BI, BJ, BL, BM, BN, BO, BQ, BR, BS, BT, BV, BW, BY, BZ, CA, CC, CD, CF, CG, CH, CI, CK, CL, CM, CN, CO, CR, CU, CV, CW, CX, CY, CZ, DE, DJ, DK, DM, DO, DZ, EC, EE, EG, EH, ER, ES, ET, FI, FJ, FK, FM, FO, FR, GA, GB, GD, GE, GF, GG, GH, GI, GL, GM, GN, GP, GQ, GR, GS, GT, GU, GW, GY, HK, HM, HN, HR, HT, HU, ID, IE, IL, IM, IN, IO, IQ, IR, IS, IT, JE, JM, JO, JP, KE, KG, KH, KI, KM, KN, KP, KR, KW, KY, KZ, LA, LB, LC, LI, LK, LR, LS, LT, LU, LV, LY, MA, MC, MD, ME, MF, MG, MH, MK, ML, MM, MN, MO, MP, MQ, MR, MS, MT, MU, MV, MW, MX, MY, MZ, NA, NC, NE, NF, NG, NI, NL, NO, NP, NR, NU, NZ, OM, PA, PE, PF, PG, PH, PK, PL, PM, PN, PR, PS, PT, PW, PY, QA, RE, RO, RS, RU, RW, SA, SB, SC, SD, SE, SG, SH, SI, SJ, SK, SL, SM, SN, SO, SR, SS, ST, SV, SX, SY, SZ, TC, TD, TF, TG, TH, TJ, TK, TL, TM, TN, TO, TR, TT, TV, TW, TZ, UA, UG, UM, US, UY, UZ, VA, VC, VE, VG, VI, VN, VU, WF, WS, YE, YT, ZA, ZM, ZW, ZZ ]
                    | **currencyCode** (CurrencyCode) : [optional] Enum [ AED, AUD, BRL, CAD, CNY, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, SAR, SEK, SGD, TRY, USD ]
                    | **customData** (list<CustomData>) : [optional] Custom data associated with the event. By default, an event can have up to 13 custom attributes. To send up to 50, or to use names of your own beyond Amazon Marketing Cloud (AMC), your account must be allowlisted; contact your Amazon Ads account team. 0..50 items
                        | **dataType** (DataType) : [optional] Enum [ INTEGER, STRING, TIMESTAMP ]
                        | **name** (string) : [required] Name of the custom attribute. Only letters, numbers and the underscore character are allowed. password
                        | **value** (string) : [required] Value of the custom attribute. Only letters, numbers and the underscore character are allowed. password
                    | **dataProcessingOptions** (DataProcessingOptions) : [optional] A list of data processing options.
                        | **options** (DataProcessingOption) : [optional] Enum [ LIMITED_DATA_USE ]
                    | **deviceInfo** (DeviceInfo) : [optional] Device information associated with the conversion event.
                        | **userAgent** (string) : [optional] Raw user agent string from the browser or app at the time of the event. Max 512 characters.
                    | **eventDescription** (EventDescription) : [required] The composite key that uniquely identifies an event.
                        | **conversionType** (ConversionType) : [required] Enum [ ADD_TO_SHOPPING_CART, APPLICATION, CHECKOUT, CONTACT, LEAD, MOBILE_APP_FIRST_START, OFF_AMAZON_PURCHASES, OTHER, PAGE_VIEW, SEARCH, SIGN_UP, SUBSCRIBE ]
                        | **dataSetName** (string) : [optional] Event DataSet name to which this event should be added to.
                        | **eventIngestionMethod** (EventIngestionMethod) : [required] Enum [ SERVER_TO_SERVER ]
                        | **eventSource** (EventSource) : [required] Enum [ ANDROID, FIRE_TV, IOS, OFFLINE, WEBSITE ]
                        | **name** (string) : [required] The name of the imported event.
                    | **eventId** (string) : [optional] The client specified id for the event. For events with the same eventId only the latest event will be kept.
                    | **eventTime** (string) : [required] The reported timestamp of when the event occurred. date-time
                    | **matchKeys** (list<MatchKey>) : [required] Array representing the user and device identifier types/values to be used for attribution to traffic events. Match key value must be normalized and hashed, except for MAID, RAMP_ID, MATCH_ID, REAL_ID, MERKLE_ID, KANTAR_ID, FIP, and AREF_TOKEN. ADID, IDFA, or FIREADID can be passed into the MAID field for mobile identifiers. 1..15 items
                        | **type** (MatchKeyType) : [required] Enum [ ADDRESS, AREF_TOKEN, CITY, EMAIL, FIP, FIRST_NAME, KANTAR_ID, LAST_NAME, MAID, MATCH_ID, MERKLE_ID, PHONE, POSTAL, RAMP_ID, REAL_ID, STATE ]
                        | **values** (list<string>) : [required] Identifier value of the customer who performed the event. SHA-256 hashed for PII-based keys; raw value for REAL_ID, MERKLE_ID, KANTAR_ID, FIP, and AREF_TOKEN. 1..1 items
                    | **unitsSold** (int) : [optional] The number of items purchased. Only applicable for OFF_AMAZON_PURCHASES event type. If not provided on the event, a default of 1 will be applied. int32
                    | **value** (float) : [optional] Represents value of the event. For OFF_AMAZON_PURCHASES conversionType, represents monetary value (min 0, max 2 decimals). For other conversionTypes, represents non-monetary value on your chosen scale (can be negative, max 2 decimals). Uses template default if not provided. double
                | **index** (int) : [required] range 0..499 int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            event_manager_view, event_manager_edit, MasterAccount_Manager
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
