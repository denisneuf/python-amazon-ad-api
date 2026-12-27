from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class Locations(Client):
    @sp_endpoint('/sd/locations', method='GET', headers=['Amazon-Advertising-API-Scope'])
    def list_locations(self, **kwargs) -> ApiResponse:
        r"""
        list_locations(self, **kwargs) -> ApiResponse

        Gets a list of locations associated with ad groups.

            query **startIndex**:*integer* | Optional. 0-indexed record offset for the result set. Defaults to 0.

            query **count**:*integer* | Optional. Number of records to include in the paged response. Defaults to max page size.

            query **stateFilter**:*string* | Optional. Restricts results to those with state within the specified comma-separated list. Must be one of: `enabled`. Default value : enabled.

            query **adGroupIdFilter**:*string* | Optional list of comma separated adGroupIds. Restricts results to locations with the specified `adGroupId`.

            query **campaignIdFilter**:*string* | Optional list of comma separated campaignIds. Restricts results to locations with the specified `campaignId`.

        Returns:

            ApiResponse

        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/sd/locations', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def create_locations(self, **kwargs) -> ApiResponse:
        r"""
        create_locations(self, **kwargs) -> ApiResponse

        Creates one or more locations associated with an ad group.

        body: | REQUIRED {'description': 'A list of up to 100 Locations for creation for each call.  1000 locations can be added for each ad group.'}

            | '**adGroupId**': *number*, {'description': 'The identifier of an existing ad group.'}
            | '**locationId**': *string*, {'description': 'The location identifier. Currently, this can correspond to either a city, state, dma, postal code, or country. Its value is discoverable using the GET /locations API.'}
            | '**state**': *string*, {'description': 'The current resource state.', 'Enum': '[ enabled, archived ]'}

        Returns:

            ApiResponse

        """
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs)

    @sp_endpoint('/sd/locations/delete', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def archive_locations(self, **kwargs) -> ApiResponse:
        r"""
        archive_locations(self, **kwargs) -> ApiResponse

        Sets the `state` of each Location clause given to `archived`.

        This is a bulk operation that accepts up to a limit of 1000 Location Expression Ids at a time.
        This deletion operation is equivalent to using the `updateTargetingClauses` operation to set the `state` property of a Location clause to `archived`.

        body: | REQUIRED {'description': 'A list of up to 1000 Location Expression Ids for archival.'}

            | '**locationExpressionIds**': *array*, {'description': 'A list of location expression identifiers to archive.', 'items': {'type': 'string'}}

        Returns:

            ApiResponse

        """
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs)
