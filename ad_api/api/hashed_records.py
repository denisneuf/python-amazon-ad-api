"""Hashed records /dp/records/hashed.

Contract: Hashed Records 3.0, the *Hashed records* child of *Data provider*.
One route: ``POST /dp/records/hashed``, plain ``application/json``.

It takes records whose identifiers are already hashed, so a data provider never
ships raw cookies or emails to Amazon.

Like its sibling, the contract asks for no identity header: only
``Authorization``, ``Amazon-Advertising-API-ClientId`` and ``Content-Type``.
This client is not allowed to call it: the service answers
``403 Client is not allowed to call this API``.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class HashedRecords(Client):
    r"""Hashed records - /dp/records/hashed

    Documentation: https://advertising.amazon.com/API/docs/en-us/data-provider/hashed-records
    """

    @sp_endpoint('/dp/records/hashed', method='POST', headers=[])
    def post_hashed_records(self, **kwargs) -> ApiResponse:
        r"""
        Sends records with hashed identifiers.

        Request Body [Required]
            The records the contract publishes, with their hashed ids.

        Returns
            ApiResponse with the outcome. Access denied answers ``403``.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
