from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse


class DspAdvertiser(Client):
    r"""DSP Advertisers - /dsp/advertisers

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-advertisers

    Requires a DSP profile (accountInfo.type = agency, subType != AMAZON_ATTRIBUTION).
    """

    @sp_endpoint('/dsp/advertisers', method='GET', headers=['Amazon-Advertising-API-Scope'])
    def list_advertisers(self, **kwargs) -> ApiResponse:
        r"""
        Lists the DSP advertisers the profile can see. Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Query Parameters

        .. list-table::
           :header-rows: 1
           :widths: 25 20 10 45

           * - Parameter
             - Type
             - Required
             - Description
           * - **startIndex**
             - int
             - No
             - Index of the first result, zero-based. Default: 0.
           * - **count**
             - int
             - No
             - Number of results to return [1, 1000]. Default: 100.
           * - **advertiserIdFilter**
             - str
             - No
             - Filter by specific advertiser ID.

        Returns
            ApiResponse: ``200`` with AdvertisersListResponse.

            .. list-table::
               :header-rows: 1
               :widths: 25 20 55

               * - Field
                 - Type
                 - Description
               * - **advertisers**
                 - list
                 - Array of advertiser objects.
               * - **advertisers[].advertiserId**
                 - str
                 - Advertiser identifier.
               * - **advertisers[].name**
                 - str
                 - Advertiser name.
               * - **advertisers[].entityId**
                 - str
                 - Entity identifier.
               * - **advertisers[].entityName**
                 - str
                 - Entity name.
               * - **totalResults**
                 - int
                 - Total matching results.
               * - **startIndex**
                 - int
                 - Index of first result returned.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/dsp/advertisers/{}', method='GET', headers=['Amazon-Advertising-API-Scope'])
    def get_advertiser(self, advertiserId: str, **kwargs) -> ApiResponse:
        r"""
        Retrieves one DSP advertiser by ID. Read only.

        **advertiserId** (str): The advertiser identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Returns
            ApiResponse: ``200`` with AdvertiserResponse.

            .. list-table::
               :header-rows: 1
               :widths: 25 20 55

               * - Field
                 - Type
                 - Description
               * - **advertiserId**
                 - str
                 - Advertiser identifier.
               * - **name**
                 - str
                 - Advertiser name.
               * - **entityId**
                 - str
                 - Entity identifier.
               * - **entityName**
                 - str
                 - Entity name.
               * - **accountInfo**
                 - object
                 - Account information (type, subType).

        Error responses: ``400``, ``401``, ``403``, ``404``, ``429``, ``500`` as application/json Error object.
        """
        return self._request(fill_query_params(kwargs.pop('path'), advertiserId), params=kwargs)