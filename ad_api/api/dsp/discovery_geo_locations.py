"""Discovery - Geo locations /dsp/geoLocations.

Contract: DSP Discovery 3.0. One **GET** route, the only read of Discovery that
needs no body: the filters are query parameters.

Path is ``/dsp/geoLocations``, with no ``v1``: unlike its siblings, this one is
not versioned in the path nor in the media type.

``Amazon-Advertising-API-ClientId`` and ``Amazon-Advertising-API-Scope`` are
required; ``Amazon-Ads-AccountId`` is optional.

Success code: **200**.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryGeoLocations(Client):
    r"""Discovery - Geo locations - /dsp/geoLocations

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-geo

    Discovers targetable geographic locations for DSP campaigns. Single GET
    route, unversioned path and media type. Filters via query params only
    (no request body). Requires ``ClientId`` and ``Scope``; ``AccountId``
    optional. ``selector`` chooses ``profile_id`` | ``account_id``. Reads: **200**.
    """

    @sp_endpoint('/dsp/geoLocations', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_geo_locations(self, **kwargs) -> ApiResponse:
        r"""
        Lists the geographic locations a campaign can target. Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Query Parameters

        .. list-table::
           :header-rows: 1
           :widths: 30 20 10 40

           * - Parameter
             - Type
             - Required
             - Description
           * - **geoLocationIdFilter**
             - str
             - No
             - Filter by specific location IDs (comma-separated).
           * - **textQuery**
             - str
             - No
             - Search term for location name.
           * - **maxResults**
             - int
             - No
             - Page size [1,1000], default 100.
           * - **nextToken**
             - str
             - No
             - Pagination token from previous response.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, optional): Advertiser account identifier.
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200`` with GeoLocationsListResponse.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **locations**
             - list
             - Array of location objects.
           * - **locations[].geoLocationId**
             - str
             - Geographic location identifier.
           * - **locations[].displayName**
             - str
             - Location display name.
           * - **locations[].countryCode**
             - str
             - ISO country code.
           * - **locations[].locationType**
             - str
             - Location type (e.g., COUNTRY, REGION, CITY, POSTAL_CODE).
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path')),
                             params=kwargs, headers=headers)