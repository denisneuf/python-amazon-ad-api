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

        **campaignId** (str): The campaign identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **flights**
                 - list[object]
                 - **Yes**
                 - Array of flight objects to create.
               * - **flights[].startDate**
                 - str
                 - **Yes**
                 - ISO 8601 start date.
               * - **flights[].endDate**
                 - str
                 - **Yes**
                 - ISO 8601 end date.
               * - **flights[].budget**
                 - object
                 - **Yes**
                 - Flight budget.
               * - **flights[].budget.amount**
                 - float
                 - **Yes**
                 - Budget amount.
               * - **flights[].budget.currency**
                 - str
                 - **Yes**
                 - Currency code (e.g., ``USD``).

        Returns
            ApiResponse: **204** with no body, or ``200``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **flights**
                 - list
                 - Array of created flight objects (200 response only).
               * - **flights[].flightId**
                 - str
                 - Flight identifier.
               * - **flights[].startDate**
                 - str
                 - ISO 8601 start date.
               * - **flights[].endDate**
                 - str
                 - ISO 8601 end date.
               * - **flights[].budget**
                 - object
                 - Flight budget.
               * - **flights[].status**
                 - str
                 - Flight status.
               * - **requestId**
                 - str
                 - Request identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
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

        **campaignId** (str): The campaign identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **flights**
                 - list[object]
                 - **Yes**
                 - Array of flight objects to update.
               * - **flights[].flightId**
                 - str
                 - **Yes**
                 - Flight identifier.
               * - **flights[].startDate**
                 - str
                 - No
                 - ISO 8601 start date.
               * - **flights[].endDate**
                 - str
                 - No
                 - ISO 8601 end date.
               * - **flights[].budget**
                 - object
                 - No
                 - Flight budget.
               * - **flights[].budget.amount**
                 - float
                 - No
                 - Budget amount.
               * - **flights[].budget.currency**
                 - str
                 - No
                 - Currency code.

        Returns
            ApiResponse: **204**, with **no body**.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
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

        **campaignId** (str): The campaign identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **flightIds**
                 - list[str]
                 - **Yes**
                 - Array of flight identifiers to delete.

        Returns
            ApiResponse: **204**, with **no body**.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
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

        **campaignId** (str): The campaign identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.flightIdFilter**
                 - object
                 - No
                 - Filter by flight IDs.
               * - **filters.flightIdFilter.flightIds**
                 - list[str]
                 - No
                 - Array of flight IDs.
               * - **filters.dateRangeFilter**
                 - object
                 - No
                 - Filter by date range.
               * - **filters.dateRangeFilter.startDate**
                 - str
                 - No
                 - ISO 8601 start date.
               * - **filters.dateRangeFilter.endDate**
                 - str
                 - No
                 - ISO 8601 end date.
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.pageSize**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Returns
            ApiResponse: ``200``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **flights**
                 - list
                 - Array of flight objects.
               * - **flights[].flightId**
                 - str
                 - Flight identifier.
               * - **flights[].campaignId**
                 - str
                 - Campaign identifier.
               * - **flights[].startDate**
                 - str
                 - ISO 8601 start date.
               * - **flights[].endDate**
                 - str
                 - ISO 8601 end date.
               * - **flights[].budget**
                 - object
                 - Flight budget.
               * - **flights[].status**
                 - str
                 - Flight status.
               * - **flights[].createdAt**
                 - str
                 - ISO 8601 creation timestamp.
               * - **flights[].updatedAt**
                 - str
                 - ISO 8601 last update timestamp.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), campaignId),
                             data=body, params=kwargs, headers=headers)