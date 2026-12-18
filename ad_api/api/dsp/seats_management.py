"""Seats /dsp/v1/seats.

Contract: D16GSeatsApiService 3.0, the *Seats* child of the *Seats* section.
Three routes, plain ``application/json``: create a seat for an advertiser, list
the current ones, and reconcile.

**The reconcile route is the odd one:** ``POST /v1/seats/reconcile``, with no
``/dsp`` and no headers declared at all. It is the only route in this package
with an empty parameter list, so it is the only one declared with
``headers=[]``.

``Amazon-Advertising-API-ClientId`` is the only required header on the other
two; ``Scope`` and ``AccountId`` are optional.

Success codes: **202** on the create, which is accepted and processed later, and
``200`` on the other two.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspSeatsManagement(Client):
    r"""Seats - /dsp/v1/seats

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-seats

    Manages DSP seats (advertiser seat assignments). Plain ``application/json``.
    Requires ``ClientId``; ``Scope`` and ``AccountId`` optional on first two.
    Reconcile route: no headers, no ``/dsp`` prefix. Create: **202** accepted.
    Others: **200**. ``selector`` chooses ``profile_id`` | ``account_id``.
    """

    @sp_endpoint('/dsp/v1/seats/advertisers/create', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_advertiser_seat(self, **kwargs) -> ApiResponse:
        r"""
        Creates a seat for an advertiser.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **advertiserId**
                 - str
                 - **Yes**
                 - The advertiser identifier.
               * - **seatType**
                 - str
                 - **Yes**
                 - The seat type. Enum: ``STANDARD``, ``PRIVILEGED``.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, optional): Profile identifier.
        - **Amazon-Ads-AccountId** (str, optional): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: **202 accepted**, the seat is created asynchronously.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **seatId**
             - str
             - Created seat identifier.
           * - **status**
             - str
             - Creation status.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/seats/advertisers/current/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_current_advertiser_seats(self, **kwargs) -> ApiResponse:
        r"""
        Lists the seats the caller holds right now. Read only, POST because the
        filter goes in the body.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **maxResults**
                 - int
                 - No
                 - Page size [1,100], default 20.
               * - **nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, optional): Profile identifier.
        - **Amazon-Ads-AccountId** (str, optional): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200``, with the seats.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **seats**
             - list
             - Array of seat objects.
           * - **seats[].seatId**
             - str
             - Seat identifier.
           * - **seats[].advertiserId**
             - str
             - Advertiser identifier.
           * - **seats[].status**
             - str
             - Seat status.
           * - **seats[].seatType**
             - str
             - Seat type (STANDARD or PRIVILEGED).
           * - **nextToken**
             - str
             - Pagination token.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/v1/seats/reconcile', method='POST', headers=[])
    def reconcile_seats(self, **kwargs) -> ApiResponse:
        r"""
        Reconciles the seats of the caller.

        Request Body [Optional]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **seatIds**
                 - list[str]
                 - No
                 - Array of seat IDs to reconcile.

        Headers

        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)
        - No ``ClientId``, ``Scope``, or ``AccountId`` headers per contract.

        Returns

        ApiResponse: ``200``.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **reconciledSeats**
             - list
             - Array of reconciled seat objects.
           * - **reconciledSeats[].seatId**
             - str
             - Seat identifier.
           * - **reconciledSeats[].status**
             - str
             - Reconciliation status.

        Note
            The contract declares **no parameters at all** for this route: no
            client id, no scope, no account. It is also the only route here
            without ``/dsp`` in the path.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)