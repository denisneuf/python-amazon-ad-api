"""Discovery - Geo locations /dsp/geoLocations.

Contract: DSP Discovery 3.0. One **GET** route, the only read of Discovery that
needs no body: the filters are query parameters.

Path is ``/dsp/geoLocations``, with no ``v1``: unlike its siblings, this one is
not versioned in the path nor in the media type.

``ClientId`` and ``Scope`` are required; ``Amazon-Ads-AccountId`` is optional.

"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryGeoLocations(Client):
    r"""Discovery - Geo locations - /dsp/geoLocations

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-geo
    """

    @sp_endpoint('/dsp/geoLocations', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_geo_locations(self, **kwargs) -> ApiResponse:
        r"""
        Lists the geographic locations a campaign can target. Read only.

        Query Parameters
            | **geoLocationIdFilter** (str): Filter by specific location IDs (comma-separated). [optional]
            | **textQuery** (str): Search term for location name. [optional]
            | **maxResults** (int): Page size [1,1000], default 100. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the locations.
            Response schema: ``GeoLocationsListResponse``.
            | **locations** (list): Array of location objects.
            |   Each: **geoLocationId** (str), **displayName** (str), **countryCode** (str), **locationType** (str).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)
