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

        Query Parameters
            | **startIndex** (int): Index of the first result, zero-based. [optional]
            | **count** (int): Number of results to return [1,1000], default 100. [optional]
            | **advertiserIdFilter** (str): Filter by specific advertiser ID. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``AdvertisersListResponse``.
            | **advertisers** (list): Array of advertiser objects.
            |   Each: **advertiserId** (str), **name** (str), **entityId** (str), **entityName** (str).
            | **totalResults** (int): Total matching results.
            | **startIndex** (int): Index of first result returned.
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/dsp/advertisers/{}', method='GET')
    def get_advertiser(self, advertiserId: str, **kwargs) -> ApiResponse:
        r"""
        Retrieves one DSP advertiser by ID. Read only.

        Path Parameters
            | **advertiserId** (str): The advertiser identifier. [required]

        Returns
            ApiResponse, ``200``.
            Response schema: ``AdvertiserResponse``.
            | **advertiserId** (str): Advertiser identifier.
            | **name** (str): Advertiser name.
            | **entityId** (str): Entity identifier.
            | **entityName** (str): Entity name.
            | **accountInfo** (object): Account information (type, subType).
        """
        return self._request(fill_query_params(kwargs.pop('path'), advertiserId), params=kwargs)
