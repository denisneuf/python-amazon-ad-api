from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class RasRetailerIdentity(Client):
    r"""
    RasRetailerIdentity(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v0 - Retail Ad Service, Retailer Identity

    One route, read only:

        POST /ras/v1/retailers/list

    What it is for: the retailers an advertiser can target in Retail Ad Service
    campaign management. The contract says it plainly: "This API allows
    advertisers to retrieve retailer details for use in Retail Ad Service
    campaign management APIs."

    Contract: ``specs/RetailerIdentityAPIforRetailAdService_prod_3p.json``
    (Retailer Identity API for Retail Ad Service 3.0, 5 300 B).

    Identity
    --------
    The only route declares two headers, both required and both the ones the
    client already sends:

        Amazon-Advertising-API-ClientId
        Amazon-Advertising-API-Scope

    No ``securitySchemes``, so the contract names no other way in.
    """

    @sp_endpoint('/ras/v1/retailers/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_retailers(self, **kwargs) -> ApiResponse:
        r"""
        list_retailers(body: dict = None) -> ApiResponse

        Amazon Ads API v0 - List retailers (operationId: RASv1ListRetailers)

        Request Body [All optional, application/json]
            | **retailerIdFilter** (dict)
                | **include** (list<string>) : [required] 0..100 retailer ids
            | **countryCodeFilter** (dict)
                | **include** (list<string>) : [required] ISO 3166-1 alpha-2, 0..100
            | **maxResults** (int) : 1..200, default 10
            | **nextToken** (string)

        Returns
            ApiResponse
                | **retailers** (list<Retailer>) : 0..200
                    | **retailerId** (string)
                    | **name** (string)
                    | **domain** (string)
                    | **countryCode** (string) : ISO 3166-1 alpha-2
                    | **status** (string) : ACTIVE | INACTIVE | RETIRED
                | **nextToken** (string)
                | **totalResults** (int64)
        """
        return self._request(
            kwargs.pop('path'),
            data=Utils.convert_body(kwargs.pop('body', None), False),
            params=kwargs,
        )
