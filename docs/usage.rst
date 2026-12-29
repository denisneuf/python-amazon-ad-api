Usage
=====

Every class in the package is a client for one Amazon entity or family,
and every method is one route. Build the client with the credentials
source you use (see :doc:`credentials`), call the method, and read the
answer off the response object.

Marketplaces
------------

The marketplace decides which Amazon host the client talks to. It
defaults to Europe (``Marketplaces.EU``, covering among others UK, FR,
IT, ES, DE, NL, AE, SE, PL and TR), so European accounts can skip it.
North America and the Far East pass it explicitly — the region
(``NA``, ``FE``) or a country of that region (``US``, ``CA``, ``MX``,
``BR``; ``JP``, ``AU``, ``SG``):

.. code-block:: python

    from ad_api.api import ads_api_v1
    from ad_api.base import Marketplaces

    result = ads_api_v1.Campaigns(marketplace=Marketplaces.NA).query_campaigns(
        body={"adProductFilter": {"include": ["SPONSORED_PRODUCTS"]}}
    )

``AD_API_DEFAULT_MARKETPLACE`` changes the default for every client; see
:doc:`variables`.

The response
------------

Methods return an ``ApiResponse``:

.. list-table::
   :header-rows: 1

   * - Attribute
     - What it holds
   * - ``payload``
     - The parsed JSON body of the answer.
   * - ``status_code``
     - The HTTP status Amazon answered with.
   * - ``headers``
     - The response headers.
   * - ``next_token``
     - The pagination token, when the answer carries one.

Paginated queries take the token back in the next call's body, under the
field that entity's contract names (``nextToken`` in v1):

.. code-block:: python

    result = ads_api_v1.Campaigns().query_campaigns(body={
        "adProductFilter": {"include": ["SPONSORED_PRODUCTS"]},
        "stateFilter": {"include": ["ENABLED"]},
        "maxResults": 100,
    })

    campaigns = result.payload.get("campaigns")
    next_token = result.next_token

Exceptions
----------

A non-success answer raises ``AdvertisingApiException`` (or the subclass
for its status code) instead of returning a response, so wrap calls in
try/except:

.. code-block:: python

    import logging

    from ad_api.api import ads_api_v1
    from ad_api.base import AdvertisingApiException

    try:
        result = ads_api_v1.Campaigns().query_campaigns(
            body={"adProductFilter": {"include": ["SPONSORED_PRODUCTS"]}}
        )
        logging.info(result.payload)
    except AdvertisingApiException as error:
        logging.error(error)

Two further exceptions are raised locally, before any request leaves,
when the identity header cannot be decided: ``MissingEndpointHeader``
and ``AmbiguousEndpointHeader``. Both name the route and what to fix;
see :doc:`config`.

Debug
-----

``debug=True`` logs the method, path, parameters, body and headers of
each request and the status and headers of the answer, which is how you
trace a call Amazon rejects. The ``Authorization`` bearer token is masked
in the logs:

.. code-block:: python

    result = ads_api_v1.Campaigns(debug=True).query_campaigns(
        body={"adProductFilter": {"include": ["SPONSORED_PRODUCTS"]}}
    )

A worked example
----------------

:doc:`reporting-example` is a complete script: request a Sponsored
Products report, poll it, download it and write it as CSV.
