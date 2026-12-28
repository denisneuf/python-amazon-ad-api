from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class AdvertiserAccounts(Client):
    r"""
    AdvertiserAccounts(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified AdvertiserAccounts endpoints

    Three routes and no delete, like the rest of the account family:

    - ``create_advertiser_accounts`` -- 1 to 100 accounts per call.
    - ``query_advertiser_accounts`` -- filter by identifier or by global flag.
    - ``update_advertiser_accounts`` -- here the mutable fields really are
      mutable: currency, time zone, display name, industry, manager link.

    Unlike Ads, Targets or AdExtensions this is not an ad-product resource, so
    there is no ``adProductFilter``; querying is by ``advertiserAccountIdFilter``
    or ``isGlobalAccountFilter``.

    ``managerAccountId`` decides what the account can run: without it the account
    is created for Sponsored Ads only, and DSP needs it set.
    """

    @sp_endpoint('/adsApi/v1/query/advertiserAccounts', method='POST', headers=[])
    def query_advertiser_accounts(self, **kwargs) -> ApiResponse:
        r"""
        query_advertiser_accounts(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query AdvertiserAccounts (operationId: QueryAdvertiserAccount)

        List advertiser accounts

        Request Body [Optional]
            | **advertiserAccountIdFilter** (AdvertiserAccountAdvertiserAccountIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..100 items
            | **isGlobalAccountFilter** (AdvertiserAccountIsGlobalAccountFilter) : [optional]
                | **include** (list<bool>) : [required] 1..1 items
            | **maxResults** (int) : [optional] default 100; range 10..100; int32
            | **nextToken** (string) : [optional]

        Returns
            ApiResponse (200)

            | **advertiserAccounts** (list<AdvertiserAccount>) : [optional] 0..100 items
                | **advertiserAccountId** (string) : [required] The unique identifier for the advertiser account.
                | **alternateIds** (list<AlternateIdentifier>) : [optional] The list of additional identifiers associated with advertising account. 0..30 items
                | **businessDetails** (list<BusinessDetail>) : [required] The business details for an advertising account, containing either an address token for sellingAccount, or an address object if the sellingAccount lacks a valid address. 1..1 items
                | **currencyCode** (CurrencyCode) : [optional] Enum [ AED, AUD, BHD, BRL, CAD, CHF, CNY, CZK, DKK, EGP, EUR, GBP, HKD, HUF, ILS, INR, JOD, JPY, KWD, MXN, MXP, NGN, NOK, NZD, PLN, ... ]
                | **displayName** (string) : [optional] Display name for the advertiser account.
                | **industryVertical** (IndustryVertical) : [optional] Enum [ AMS Keyword, AMS Self Service, Automotive, Consumer Goods, Entertainment, Financial Services, Hardware & Electronics, Health, House Ads, Public Services, Remnant Networks, Retail Goods & Services, Software, Telecommunications, Travel, Twitch, Twitch TV, Web Media, eCommerce ]
                | **isGlobalAccount** (bool) : [optional] Indicates whether the advertising account is global or not.
                | **isTestAccount** (bool) : [optional] Indicates whether the advertising account is a test account or not.
                | **managerAccountId** (string) : [optional] Manager Account ID to link to the advertiser account. Required for ADSP-enabled accounts. Without this parameter, accounts will only be enabled for Sponsored Ads.
                | **sellingAccountLinkRequests** (list<SellingAccountLinkRequest>) : [optional] The selling account link requests for an advertiser account, containing details for linking. 0..1 items
                | **status** (AdvertiserAccountStatus) : [required] The current status of an AdvertiserAccount, including a status code and a human-readable message.
                | **timeZoneIana** (TimeZoneIana) : [optional] Each enum member is in the IANA Time Zone Database Enum [ America/Anchorage, America/Caracas, America/Chicago, America/Denver, America/Halifax, America/Los_Angeles, America/Mexico_City, America/New_York, America/Sao_Paulo, America/St_Johns, Asia/Almaty, Asia/Baghdad, Asia/Bangkok, Asia/Dubai, Asia/Hong_Kong, Asia/Kabul, Asia/Kathmandu, Asia/Kolkata, Asia/Magadan, Asia/Riyadh, Asia/Shanghai, Asia/Singapore, Asia/Tehran, Asia/Tokyo, Asia/Yekaterinburg, ... ]
            | **nextToken** (string) : [optional]

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
        """
        headers = {"Accept": "application/json", "Content-Type": "application/json"}
        body = kwargs.pop('body', None)
        return self._request(
            kwargs.pop('path'),
            params=kwargs,
            headers=headers,
            **({'data': Utils.convert_body(body, False)} if body is not None else {})
        )

    @sp_endpoint('/adsApi/v1/create/advertiserAccounts', method='POST', headers=[])
    def create_advertiser_accounts(self, **kwargs) -> ApiResponse:
        r"""
        create_advertiser_accounts(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create AdvertiserAccounts (operationId: CreateAdvertiserAccount)

        Request Body [Required]
            | **advertiserAccounts** (list, 1..100) [required]

              Each element:
                | **businessDetails** (list, exactly 1) [required]
                  Carries either ``addressToken`` for an existing selling account
                  address, or ``address`` when that account has none. Also accepts
                  ``businessRegistrationNumber`` and ``website``.
                | **currencyCode** (string) [optional] Enum of 34 ISO codes,
                  including ``EUR``, ``USD``, ``GBP``
                | **displayName** (string) [optional] name shown for the account
                | **industryVertical** (string) [optional] Enum of 19 sectors
                | **isTestAccount** (boolean) [optional]
                | **managerAccountId** (string) [optional] Required for
                  ADSP-enabled accounts; without it the account is created for
                  Sponsored Ads only.
                | **sellingAccountLinkRequests** (list, 0..1) [optional]
                | **timeZoneIana** (string) [optional] Enum of 42 IANA zones

        The full enum lists live in the contract; they are not repeated here.

        Returns
            ApiResponse

        Returns (207)
            | **error** (list<ErrorsIndex>) : [optional] 0..100 items
            | **success** (list<AdvertiserAccountMultiStatusSuccess>) : [optional] 0..100 items

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
        """
        headers = {"Accept": "application/json", "Content-Type": "application/json"}
        return self._request(
            kwargs.pop('path'),
            data=Utils.convert_body(kwargs.pop('body'), False),
            params=kwargs,
            headers=headers,
        )

    @sp_endpoint('/adsApi/v1/update/advertiserAccounts', method='POST', headers=[])
    def update_advertiser_accounts(self, **kwargs) -> ApiResponse:
        r"""
        update_advertiser_accounts(body: dict) -> ApiResponse

        Amazon Ads API v1 - Update AdvertiserAccounts (operationId: UpdateAdvertiserAccount)

        Request Body [Required]
            | **advertiserAccounts** (list) [required]

              Each element:
                | **advertiserAccountId** (string) [required] account to update
                | **businessDetails** (list) [optional]
                | **currencyCode** (string) [optional]
                | **displayName** (string) [optional]
                | **industryVertical** (string) [optional]
                | **isTestAccount** (boolean) [optional]
                | **managerAccountId** (string) [optional]
                | **sellingAccountLinkRequests** (list) [optional]
                | **timeZoneIana** (string) [optional]

        Returns
            ApiResponse

        Returns (207)
            | **error** (list<ErrorsIndex>) : [optional] 0..100 items
            | **success** (list<AdvertiserAccountMultiStatusSuccess>) : [optional] 0..100 items

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
        """
        headers = {"Accept": "application/json", "Content-Type": "application/json"}
        return self._request(
            kwargs.pop('path'),
            data=Utils.convert_body(kwargs.pop('body'), False),
            params=kwargs,
            headers=headers,
        )
