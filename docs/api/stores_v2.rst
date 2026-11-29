Stores
======

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/reference/2/stores

.. warning::

    **Not implemented.** The route answers ``404 NOT_FOUND``, *Method Not
    Found*, on every marketplace host this package speaks to: NA
    (``advertising-api.amazon.com``), EU (``advertising-api-eu.amazon.com``)
    and JP (``advertising-api-fe.amazon.com``). Measured on 2026-11-29 with one
    account and the same identity headers. The vendor publishes the page and the
    gateway does not route it, so there is nothing to wrap yet.

    The vendor page also publishes no OpenAPI spec for this family, which is why
    the **Specification** row is missing. Do not add one: there is no contract to
    point at.

Use this interface to request and retrieve store information. This can be used
for Sponsored Brands campaign creation, to pull the store URL information, and
for asset registration for Stores.

listStores — ``GET /v2/stores``
    Retrieves a list of stores for a given advertiser.

    ===========  ==================================
    Status       Response object
    ===========  ==================================
    200          List of ``StoreInfoResponse``
    401          ``Error``
    404          ``Error``
    ===========  ==================================

StoreInfoResponse
    ``code`` (string)
        The response code.

    ``entityId`` (string)
        The entity ID.

    ``storeName`` (string)
        The name of the store.

    ``brandEntityId`` (string)
        ID used in campaign creation and asset registration.

    ``storePageInfo`` (StorePageInfo)
        The information related to the store.

StorePageInfo
    ``storePageId`` (string)
        The ID of the store.

    ``storePageUrl`` (string)
        The store url page. Can be used for SB campaigns as a possible landing
        page.

    ``storePageName`` (string)
        The page name. Defaults to Home for the main store page.

.. code-block:: json

    [
      {
        "code": "SUCCESS",
        "entityId": "ENTITY6SICSOL71XVX",
        "storeName": "Test 1",
        "brandEntityId": "ENTITY6SICSOL71XVX",
        "storePageInfo": [
          {
            "storePageId": "75233FD4-DC27-4D39-A3AE-2DDBEE144AD2",
            "storePageUrl": "https://www.amazon.com/stores/page/75233FD4-DC27-4D39-A3AE-2DDBEE144AD2",
            "storePageName": "Home"
          }
        ]
      }
    ]
