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

        Operation ID: ``listCurrentSeats``

        Request Body (application/vnd.dspseats.v{version}+json, optional)
            Filter object for pagination.

            - **maxResults** (int): Page size [1,100], default 20. [optional]
            - **nextToken** (str): Pagination token from previous response. [optional]

        Query Parameters
            None.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Advertising-API-Manager-Account (str, required): Manager account identifier (replaces account ID).
            Content-Type: application/vnd.dspseats.v{version}+json (set automatically)
            Accept: application/vnd.dspseats.v{version}+json (set automatically)

        Keyword Args

            - **version** (str): Media type version, ``1`` or ``2`` (default: "1"). [optional]
            - **selector** (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse: ``200`` with SeatsListResponse.

            - **seats** (list): Array of seat objects.

              Each seat object:

              - **seatId** (str): Seat identifier.
              - **advertiserId** (str): Advertiser identifier.
              - **status** (str): Seat status.
              - **seatType** (str): Seat type.

            - **nextToken** (str): Pagination token for next page.
            - **totalResults** (int): Total matching results.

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
