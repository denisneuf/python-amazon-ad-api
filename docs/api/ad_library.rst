Ad library
===========


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/ad-library
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdLibraryAPI_prod_3p.json

The public library of ads Amazon has run, searchable by advertiser, brand, site
and dates. It is **not** the ads of your account: it reads any account's ads,
and it is the one family here that asks for no profile.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    ad_library/list_ads
    ad_library/get_ad

.. autoclass:: ad_api.api.AdLibrary
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /adRepository/ads/list``
         - ``list_ads``
         - ``vnd.adsrepository.v1.1``
         - ``200``
       * - ``GET /adRepository/ads/{id}``
         - ``get_ad``
         - ``vnd.adsrepository.v1.1``
         - ``200``

    Both decorators carry ``headers=[]``: they take **no** profile and no
    account. The only identity header is ``Amazon-Advertising-API-ClientId``,
    which the client already sends. Adding ``Amazon-Advertising-API-Scope``
    changes nothing, and sending it alone answers
    ``400 Must specify client ID header``.

    ### The filters

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``advertiserName``
         - string
         - The advertiser to look for.
       * - ``nameMatchType``
         - string
         - ``CONTAINS`` or ``EXACT_MATCH``.
       * - ``advertisementPurpose``
         - string
         - Product, service or brand inside the ad.
       * - ``siteName``
         - string
         - The Amazon site, such as ``amazon.es``.
       * - ``isRestricted``
         - boolean
         - Ads paused, removed or suppressed.
       * - ``deliveryAfterDateUtc``
         - string
         - ``YYYY-MM-DD``, UTC.
       * - ``deliveryBeforeDateUtc``
         - string
         - ``YYYY-MM-DD``, UTC.
       * - ``maxResults``
         - integer
         - Default 10, from 1 to 1000.
       * - ``nextToken``
         - string
         - Token from a previous answer.

    None of them is required. Leaving the body empty lists everything the library
    holds, which is a lot: send ``maxResults`` and a filter.

    ### The answer

    | ``ads``: the page.
    | ``totalResults``: everything the filter matches, not the page.
    | ``nextToken``: pagination.

    Each ad carries ``id`` (``amzn1.vse.video.<uuid>`` in the entries seen),
    ``type`` (``AD`` or ``AFFILIATE_MARKETING_CONTENT``), ``advertiserName``,
    ``advertisementPurpose``, ``contentUrls``, ``contents``,
    ``deliveryAfterDateUtc``, ``isRestricted``, ``recipientsBreakdown`` and
    ``subjectMatterUrl``.

    Fields the library has no value for come as the string ``NOT_AVAILABLE``,
    not as null. Check for that name before printing a URL.

    ### Two things the probe showed

    **The name match is loose and ``EXACT_MATCH`` did not bite.** With
    ``advertiserName: "Nike"`` the answer brought ``Nikena`` and ``Nikerria`` in
    the same page, and asking for ``nameMatchType: "EXACT_MATCH"`` returned the
    same mix. Treat the filter as a hint and check ``advertiserName`` yourself.

    **``totalResults`` counts the filter, not the page.** ``maxResults: 3`` over
    that name answered three rows and ``totalResults`` in the thousands. Read the
    two numbers separately or the count looks like a bug.

    ### Example listing

    .. code-block:: python

        from ad_api.api import AdLibrary

        client = AdLibrary(account='my_account', debug=False)

        res = client.list_ads(body={
            "advertiserName": "Nikena",
            "maxResults": 10,
        })

        payload = res.payload
        print(payload["totalResults"])
        for ad in payload["ads"]:
            print(ad["id"], ad["type"], ad["subjectMatterUrl"])

    ### Example reading one ad

    .. code-block:: python

        res = client.get_ad("amzn1.vse.video.<uuid>")
        ad = res.payload["ad"]
        print(ad["advertiserName"], ad["isRestricted"])
