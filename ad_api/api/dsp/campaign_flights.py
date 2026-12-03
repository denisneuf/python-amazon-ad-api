"""Campaign flights /dsp/v1/campaigns/{campaignId}/flights.

Contract: Campaign Flights - V1 3.0. The flights of a campaign: the windows in
which it delivers, always scoped to one campaign through the path.

Plain ``application/json``. Two things to watch:

- **204 is the usual answer**, with no body, on the create, the delete and the
  patch. The create can also answer 200; the contract declares both.
- The list is a POST that answers 200.

``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId`` are required,
``Scope`` is optional.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspCampaignFlights(Client):
    r"""Campaign flights - /dsp/v1/campaigns/{campaignId}/flights

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-ad-group-campaign-flights
    """

    @sp_endpoint('/dsp/v1/campaigns/{}/flights', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_flights(self, campaignId, **kwargs) -> ApiResponse:
        r"""
        Creates flights on a campaign.

        Path Parameters

        - ``campaignId`` (str): the campaign. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **204** with no body, or ``200``. The contract declares both.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), campaignId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns/{}/flights', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_flights(self, campaignId, **kwargs) -> ApiResponse:
        r"""
        Updates the flights of a campaign. Same path as the create.

        Path Parameters

        - ``campaignId`` (str): the campaign. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **204**, with **no body**. Do not read the payload.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), campaignId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns/{}/flights/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_flights(self, campaignId, **kwargs) -> ApiResponse:
        r"""
        Deletes flights from a campaign.

        Path Parameters

        - ``campaignId`` (str): the campaign. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **204**, with **no body**.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), campaignId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns/{}/flights/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_flights(self, campaignId, **kwargs) -> ApiResponse:
        r"""
        Lists the flights of a campaign. Read only.

        Path Parameters

        - ``campaignId`` (str): the campaign. [required]

        Query Params

        - ``maxResults``, ``nextToken``. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the flights.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), campaignId),
                             data=body, params=kwargs, headers=headers)
