"""Locations /locations/list.

Contract: Locations 3.0. One ``POST`` route, plain ``application/json`` in the
body and in the answer, so there is no media type version to build here. It is
the second child of *Discovery*, next to *Targetable entities*.

**US only, and that is two things at once.** The route lives in the NA
partition, so a US profile must go to ``advertising-api.amazon.com``: sent to
the EU host it answers ``400 Profile not found``. And even in the right
partition an EU profile, which is legitimate on the EU host, gets ``200`` with
``{"locations": []}``: the route only carries data for the United States.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class Locations(Client):
    r"""Locations - /locations/list

    Documentation: https://advertising.amazon.com/API/docs/en-us/locations
    """

    @sp_endpoint('/locations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_locations(self, **kwargs) -> ApiResponse:
        r"""
        Lists the locations that match the filters given. Read only.

        Request Body [Required in practice]
            | **filters** (list): at least one filter. The contract does not
            |   mark it required, but sending a body without it answers
            |   ``400 Value null at ``filters`` failed to satisfy constraint``.

        Each filter takes ``field`` and ``values``:

        - ``field`` (str): ``locationId``, ``name`` or ``category``.
        - ``values`` (list): the values to match. The ``name`` field is a
          fuzzy search; for ``category`` the values are ``CITY``, ``STATE``,
          ``DMA``, ``COUNTRY`` or ``POSTAL_CODE``.

        The filters combine with AND: an item must match all of them.

        Returns
            ApiResponse with ``locations``, a list of items carrying
            ``locationId``, ``name`` and ``category``. There is no pagination
            in the answer.

        **US only.** A US profile answers on the NA host; on the EU host it is
        ``400 Profile not found``. An EU profile on its own host answers ``200``
        with ``locations: []``, because the route only carries data for the
        United States.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
