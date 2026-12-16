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
    """

    @sp_endpoint('/dsp/v1/seats/advertisers/create', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_advertiser_seat(self, **kwargs) -> ApiResponse:
        r"""
        Creates a seat for an advertiser.

        Request Body [Required]
            Plain ``application/json``.
            | **advertiserId** (str): The advertiser identifier. [required]
            | **seatType** (str): The seat type. Enum: ``STANDARD``, ``PRIVILEGED``. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **202 accepted**: the seat is created asynchronously.
            Response schema: ``SeatCreateResponse``.
            | **seatId** (str): Created seat identifier.
            | **status** (str): Creation status.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/seats/advertisers/current/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_current_advertiser_seats(self, **kwargs) -> ApiResponse:
        r"""
        Lists the seats the caller holds right now. Read only, POST because the
        filter goes in the body.

        Request Body [Optional]
            Plain ``application/json`` filter object.
            | **maxResults** (int): Page size [1,100], default 20. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the seats.
            Response schema: ``SeatsListResponse``.
            | **seats** (list): Array of seat objects.
            |   Each: **seatId** (str), **advertiserId** (str), **status** (str), **seatType** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/v1/seats/reconcile', method='POST', headers=[])
    def reconcile_seats(self, **kwargs) -> ApiResponse:
        r"""
        Reconciles the seats of the caller.

        Request Body [Optional]
            Plain ``application/json``.
            | **seatIds** (list[str]): Array of seat IDs to reconcile. [optional]

        Returns
            ApiResponse, ``200``.
            Response schema: ``SeatReconcileResponse``.
            | **reconciledSeats** (list): Array of reconciled seat objects.
            |   Each: **seatId** (str), **status** (str).

        Note
            The contract declares **no parameters at all** for this route: no
            client id, no scope, no account. It is also the only route here
            without ``/dsp`` in the path.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
