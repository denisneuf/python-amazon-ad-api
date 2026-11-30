from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class RasRetailerIdentity(Client):
    r"""Retail Ad Service - Retailer identity - /ras/v1"""

    @sp_endpoint('/ras/v1/retailers/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_retailers(self, **kwargs) -> ApiResponse:
        r"""
        headers = {'Accept': 'application/json'}
        list_retailers(body: (dict, str) = None) -> ApiResponse

        Returns an array of all active retailers. The retailers an advertiser
        can target in Retail Ad Service campaign management bodies.

        Requires one of these permissions: [] (the contract declares none).

        Kwargs:

        **retailerIdFilter**: *dict* (body) [optional]
            | { **include**: *list<string>* [required] 0..100 retailer ids }

        **countryCodeFilter**: *dict* (body) [optional]
            | { **include**: *list<string>* [required] ISO 3166-1 alpha-2, 0..100 }

        **maxResults**: *integer* (body) [optional] 1..200, default 10

        **nextToken**: *string* (body) [optional]

        **body**: *dict or str* (data) [optional]
            | {
            |   "retailerIdFilter": {"include": ["string"]},
            |   "countryCodeFilter": {"include": ["US"]},
            |   "maxResults": 10,
            |   "nextToken": "string"
            | }

            No member is required: an empty body answers the default page.
            The probe sends ``{"maxResults": 200}`` and gets the whole list.

        Returns ApiResponse

            | **retailers**: *list* 0..200
            |     **retailerId**, **name**, **domain**, **countryCode**,
            |     **status** (ACTIVE | INACTIVE | RETIRED)
            | **nextToken**: *string*
            | **totalResults**: *integer*

        """
        headers = {'Accept': 'application/json'}
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers, **({'data': Utils.convert_body(body, False)} if body is not None else {}))
