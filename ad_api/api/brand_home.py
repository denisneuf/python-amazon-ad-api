from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class BrandHome(Client):
    r"""
    BrandHome(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v0 - Brand Home

    Two routes, both POST: the stores of an advertiser, and the pages inside
    one store.

        POST /brand/stores/v1/stores/list
        POST /brand/stores/v1/storePages/list

    Not the same family as :class:`~ad_api.api.v1.BrandStores`
    (``/adsApi/v1/query/brandStores``): that one is the v1 query and demands a
    ``storeNameFilter``; this one lists stores by advertiser and pages by
    store.

    Contract: ``specs/BrandHome_prod_3p.json`` (Brand Home 3.0, 9 050 B,
    sha256 8cbb22a5...789eaf).

    Media types, copied from the contract
    -------------------------------------
    Each route declares its own ``Content-Type``, and bare
    ``application/json`` is NOT among them:

        stores/list      application/vnd.bhstoreslist.v1+json
        storePages/list  application/vnd.bhstorepageslist.v1+json

    Measured against the service (2026-11-30, leadtech_fr)
    ---------------------------------------------------------
    Both routes answer 200. What the service accepts:

    * **Identity**: ``Amazon-Advertising-API-Scope`` only. Sending
      ``Amazon-Advertising-AccountId`` or ``Amazon-Advertising-GlobalAccountId``
      instead answers 400 "profile ID required".
    * **Media type**: the one the contract declares, or its BNF twin
      (``application/brandStores.ListStores.v1+json``). Bare
      ``application/json`` answers 400 "Cannot consume content type".
    * **``identifierType``**: ``ENTITY_ID`` on stores, ``STORE`` on pages.
      ``BRAND_AID_ID`` answers 400 "not supported".
    * **``identifier``**: required on both, and it must match the entity id the
      service derives from the identity headers. Stores take the advertiser
      entity (``ENTITY3412Q8SIECJWW``); pages take the ``storeId`` returned by
      stores (``106FD13E-...``).

    Getting the advertiser entity id: the service truncates it in the error
    ("entityId derived from headers = ENTITY3412Q8SIE" for a 21-char id), so
    send a wrong value once and read the next message, which carries the full
    one.

    ``identifierType``, in the contract and in practice
    ---------------------------------------------------
    The contract lists ``ASIN``, ``BRAND_AID_ID``, ``ENTITY_ID``, ``GCOR``,
    ``NODE`` and ``STORE``; the service accepts ``ENTITY_ID`` on stores and
    ``STORE`` on pages, and refuses ``BRAND_AID_ID`` on both.
    """

    @sp_endpoint('/brand/stores/v1/stores/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_stores(self, **kwargs) -> ApiResponse:
        r"""
        list_stores(body: dict) -> ApiResponse

        Amazon Ads API v0 - Brand Home ListStores (operationId: ListStores)

        Request Body [identifier and identifierType are REQUIRED by the service]
            | **identifier** (string) : [required] advertiser entityId, ENTITY3412Q8SIECJWW in leadtech_fr
            | **identifierType** (string) : [required] ENTITY_ID (the only value the service accepts here)
            | **maxResults** (int) [optional] : 1..30, default 30
            | **nextToken** (string) [optional]

        The contract marks no member as required and the probe answers 400
        "Both identifier and identifierType need to be present." without
        them, so they are required here.

        Media type
            application/vnd.bhstoreslist.v1+json

        Returns
            ApiResponse
                | **stores** (list<StoreInfo>) : may be empty; each one 200-tested
                    | **storeId** (string)
                    | **storeName** (string)
                    | **brandEntityId** (string)
                    | **storeStatus** (State) : APPROVED | CANCELED | DRAFT | LIVE | PENDING | REJECTED | SCHEDULED
                | **nextToken** (string)
        """
        headers = {
            "Accept": 'application/json',
            "Content-Type": 'application/vnd.bhstoreslist.v1+json',
        }
        return self._request(
            kwargs.pop('path'),
            data=Utils.convert_body(kwargs.pop('body'), False),
            params=kwargs,
            headers=headers,
        )

    @sp_endpoint('/brand/stores/v1/storePages/list', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def list_store_pages(self, **kwargs) -> ApiResponse:
        r"""
        list_store_pages(body: dict) -> ApiResponse

        Amazon Ads API v0 - Brand Home ListPages (operationId: ListPages)

        Request Body [Required]
            | **identifier** (string) : [required] storeId from list_stores
            | **identifierType** (string) : [required] STORE (BRAND_AID_ID answers not supported)
            | **maxResults** (int) [optional] : 1..30, default 30
            | **nextToken** (string) [optional]

        Media type
            application/vnd.bhstorepageslist.v1+json

        Returns
            ApiResponse
                | **storePages** (list<StorePageInfo>)
                    | **storePageId** (string)
                    | **storePageUrl** (string)
                    | **storePageName** (string)
                    | **storePageStatus** (State)
                | **nextToken** (string)
        """
        headers = {
            "Accept": 'application/json',
            "Content-Type": 'application/vnd.bhstorepageslist.v1+json',
        }
        return self._request(
            kwargs.pop('path'),
            data=Utils.convert_body(kwargs.pop('body'), False),
            params=kwargs,
            headers=headers,
        )
