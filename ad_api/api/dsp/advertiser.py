from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse


class DspAdvertiser(Client):
    r"""DSP Advertisers - /dsp/advertisers

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-advertisers

    Requires a DSP profile (accountInfo.type = agency, subType != AMAZON_ATTRIBUTION).
    """

    @sp_endpoint('/dsp/advertisers', method='GET')
    def list_advertisers(self, **kwargs) -> ApiResponse:
        r"""
        Lists the DSP advertisers the profile can see. Read only.

        Operation ID: ``listAdvertisers``

        Query Parameters

        - **startIndex** (int, optional): Index of the first result, zero-based. Default: 0.
        - **count** (int, optional): Number of results to return [1, 1000]. Default: 100.
        - **advertiserIdFilter** (str, optional): Filter by specific advertiser ID.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): Account identifier.
            Accept: application/json (set automatically)

        Returns
            ApiResponse: ``200`` with AdvertisersListResponse.

            - **advertisers** (list): Array of advertiser objects.

              Each advertiser object:

              - **advertiserId** (str): Advertiser identifier.
              - **name** (str): Advertiser name.
              - **entityId** (str): Entity identifier.
              - **entityName** (str): Entity name.

            - **totalResults** (int): Total matching results.
            - **startIndex** (int): Index of first result returned.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/dsp/advertisers/{}', method='GET')
    def get_advertiser(self, advertiserId: str, **kwargs) -> ApiResponse:
        r"""
        Retrieves one DSP advertiser by ID. Read only.

        Operation ID: ``getAdvertiser``

        Path Parameters

        - **advertiserId** (str, required): The advertiser identifier.

        Query Parameters
            None.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): Account identifier.
            Accept: application/json (set automatically)

        Returns
            ApiResponse: ``200`` with AdvertiserResponse.

            - **advertiserId** (str): Advertiser identifier.
            - **name** (str): Advertiser name.
            - **entityId** (str): Entity identifier.
            - **entityName** (str): Entity name.
            - **accountInfo** (object): Account information (type, subType).

        Error responses: ``400``, ``401``, ``403``, ``404``, ``429``, ``500`` as application/json Error object.
        """
        return self._request(fill_query_params(kwargs.pop('path'), advertiserId), params=kwargs)
