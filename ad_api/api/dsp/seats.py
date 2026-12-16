"""Seats and Seat IDs /dsp/seats.

Contract: Seat IDs 3.0, the *Seat IDs* child of *Seats*. One read route,
``vnd.dspseats``, and two versions: ``v1`` and ``v2``.

``ClientId`` is required; ``Scope`` and **``Amazon-Ads-Manager-AccountId``**
are optional: this is one of the few routes that accepts the manager header,
and there is no ``Amazon-Ads-AccountId`` at all.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspSeats(Client):
    r"""Seat IDs - /dsp/seats

    Documentation: https://advertising.amazon.com/API/docs/en-us/seat-ids
    """

    @sp_endpoint('/dsp/seats/current/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Advertising-API-Manager-Account'])
    def list_current_seats(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the seats of the caller. Read only.

        This is the only route so far that accepts ``Amazon-Ads-Manager-AccountId``
        without an ``Amazon-Ads-AccountId``: the manager replaces the account.

        Request Body [Optional]
            Media type: ``application/vnd.dspseats.v{version}+json``
            | **maxResults** (int): Page size [1,100], default 20. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1`` or ``2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the seats.
            Response schema: ``SeatsListResponse``.
            | **seats** (list): Array of seat objects.
            |   Each: **seatId** (str), **advertiserId** (str), **status** (str), **seatType** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspseats.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
