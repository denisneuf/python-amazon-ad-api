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

    Manages campaign flight windows (delivery schedules). Uses plain ``application/json``.
    Requires ``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId``;
    ``Amazon-Advertising-API-Scope`` optional. ``selector`` chooses ``profile_id`` | ``account_id``.
    Writes return **204** (no body) or **200**; list returns **200**.
    """

    @sp_endpoint('/dsp/v1/campaigns/{}/flights', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_flights(self, campaignId, **kwargs) -> ApiResponse:
        r"""
        Creates flights on a campaign.

        Path Parameters
            | **campaignId** (str): The campaign identifier. [required]

        Request Body [Required]
            Media type: ``application/json``
            | **flights** (list[object]): Array of flight objects to create. [required]
            |   Each object:
            |   | **startDate** (str): ISO 8601 start date. [required]
            |   | **endDate** (str): ISO 8601 end date. [required]
            |   | **budget** (object): Flight budget. [required]
            |   |   **amount** (float): Budget amount. [required]
            |   |   **currency** (str): Currency code (e.g., ``USD``). [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **204** with no body, or ``200``.
            Response schema (200): ``FlightsCreateResponse``.
            | **flights** (list): Array of created flight objects.
            |   Each: **flightId** (str), **startDate** (str), **endDate** (str),
            |     **budget** (object), **status** (str).
            | **requestId** (str): Request identifier.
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
            | **campaignId** (str): The campaign identifier. [required]

        Request Body [Required]
            Media type: ``application/json``
            | **flights** (list[object]): Array of flight objects to update. [required]
            |   Each object:
            |   | **flightId** (str): Flight identifier. [required]
            |   | **startDate** (str): ISO 8601 start date. [optional]
            |   | **endDate** (str): ISO 8601 end date. [optional]
            |   | **budget** (object): Flight budget. [optional]
            |   |   **amount** (float), **currency** (str).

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
            | **campaignId** (str): The campaign identifier. [required]

        Request Body [Required]
            Media type: ``application/json``
            | **flightIds** (list[str]): Array of flight identifiers to delete. [required]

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
            | **campaignId** (str): The campaign identifier. [required]

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **flightIdFilter** (object): Filter by flight IDs.
            |     **flightIds** (list[str]): Array of flight IDs.
            |   **dateRangeFilter** (object): Filter by date range.
            |     **startDate** (str), **endDate** (str).
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the flights.
            Response schema: ``FlightsListResponse``.
            | **flights** (list): Array of flight objects.
            |   Each: **flightId** (str), **campaignId** (str), **startDate** (str),
            |     **endDate** (str), **budget** (object), **status** (str),
            |     **createdAt** (str), **updatedAt** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), campaignId),
                             data=body, params=kwargs, headers=headers)