"""Seats and Seat IDs /dsp/seats.

Contract: Seat IDs 3.0, the *Seat IDs* child of *Seats*. One read route,
``vnd.dspseats``, and two versions: ``v1`` and ``v2``.

Required headers: ``Amazon-Advertising-API-Scope``, ``Amazon-Advertising-API-Manager-Account``
Optional: ``Amazon-Advertising-API-ClientId`` (added by client)
No ``Amazon-Ads-AccountId`` header — manager account replaces it.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspSeats(Client):
    r"""Seat IDs - /dsp/seats

    Documentation: https://advertising.amazon.com/API/docs/en-us/seat-ids

    Lists seat IDs for the caller. Uses ``application/vnd.dspseats.v{version}+json``
    media type (versions 1 and 2). Requires ``Amazon-Advertising-API-Scope`` and
    ``Amazon-Advertising-API-Manager-Account`` headers (no ``Amazon-Ads-AccountId``
    — the manager account replaces it). ``Amazon-Advertising-API-ClientId``
    is sent by client automatically. Returns ``200``.
    """

    @sp_endpoint('/dsp/seats/current/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Advertising-API-Manager-Account'])
    def list_current_seats(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the seats of the caller. Read only.

        This is the only route that accepts ``Amazon-Advertising-API-Manager-AccountId``
        without an ``Amazon-Ads-AccountId``: the manager replaces the account.

        Keyword Args
            - **version** (str): Media type version, ``1`` or ``2`` (default: "1") [optional]
            - **selector** (str): ``profile_id`` or ``account_id`` [optional]
            - **body** (dict): Filter object for pagination [optional]

              - **maxResults** (int): Page size [1,100], default 20.
              - **nextToken** (str): Pagination token from previous response.

        Returns
            ApiResponse: ``200`` with SeatsListResponse (application/vnd.dspseats.v{version}+json).

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **seats**
                 - list[object]
                 - Array of seat objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            Each seat object:

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **seatId**
                 - str
                 - Seat identifier.
               * - **advertiserId**
                 - str
                 - Advertiser identifier.
               * - **status**
                 - str
                 - Seat status.
               * - **seatType**
                 - str
                 - Seat type.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspseats.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
