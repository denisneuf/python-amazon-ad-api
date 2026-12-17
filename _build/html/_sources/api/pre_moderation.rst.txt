Pre-moderation
===============


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/pre-moderation
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/PreModeration_prod_3p.json

Takes the pieces of an ad before it is published and answers whether each one
passes Amazon policy, plus which rule it breaks and which words triggered it
when it does not.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    pre_moderation/post_pre_moderation

.. autoclass:: ad_api.api.PreModeration
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /preModeration``
         - ``post_pre_moderation``
         - ``application/json``
         - ``200``

    There is no ``vnd`` media type here: the body and the answer are plain
    ``application/json``, and the contract declares no version to build.

    ### The headers

    ``Amazon-Advertising-API-Scope``, the profile, plus
    ``Amazon-Advertising-API-ClientId``. The contract also lists
    ``Amazon-Ads-AccountId`` as optional; the client already sends the scope
    from the account, so nothing else has to be passed.

    ### The body

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``adProgram``
         - string
         - **Required.** ``DSP``, ``DSP_IMAGE``, ``DSP_REC``,
           ``DSP_THIRD_PARTY``, ``DSP_CONSOLIDATED_TEMPLATE``,
           ``SPONSORED_BRANDS``, ``SPONSORED_BRANDS_SPOTLIGHT``,
           ``SPONSORED_BRANDS_VIDEO``, ``SPONSORED_DISPLAY``,
           ``SPONSORED_DISPLAY_NOT_SOLD_ON_AMAZON``, ``SPONSORED_TV``,
           ``STORES``.
       * - ``locale``
         - string
         - **Required.** Hyphenated, such as ``fr-FR`` or ``es-ES``.
       * - ``recordId``
         - string
         - Your own id for the request. It comes back unchanged.
       * - ``targetLanguage``
         - string
         - The language the ad is written in.

    Then the components, up to **ten of each** in one request:

    .. list-table::
        :header-rows: 1

       * - Field
         - Members
       * - ``textComponents``
         - ``componentType`` (``BRAND_NAME``, ``HEADLINE`` or ``OTHER_TEXT``),
           ``id`` and ``text``. All three required.
       * - ``imageComponents``
         - ``componentType``, ``id`` and ``url``, plus ``landingPage``.
           ``componentType``, ``id`` and ``url`` required.
       * - ``videoComponents``, ``thirdPartyComponents``
         - The same shape as an image: a url and its type.
       * - ``asinComponents``, ``dateComponents``, ``urlComponents``
         - Their own component type and value.

    The ``id`` is yours: it is the only way to tell which component failed,
    because the answer keeps the order but the entries carry no name.

    ### The answer

    | ``preModerationId``: the id of this run.
    | ``adProgram`` and ``locale``: echoed back.
    | One list per component family sent.

    Each entry carries ``id``, ``componentType``, ``preModerationStatus``,
    ``corrections`` and ``policyViolations``. The status is **APPROVED** or
    **REJECTED**, and a rejected component lists its violations with ``name``,
    ``policyDescription``, ``type`` and ``textEvidences``, where
    ``violatingText`` and ``position`` point at the offending words.

    ### Sentinel: the locale drives the check

    ``locale`` is not decoration. Send ``es-ES`` against a French profile and
    the answer is still ``200``, with the component ``REJECTED`` and a
    ``LANGUAGE_UNSUPPORTED`` violation saying the text does not match the
    language of the site. It reads like a broken ad when it is the wrong locale.
    An approved component has an empty ``policyViolations``.

    ### Example python

    .. code-block:: python

        from ad_api.api import PreModeration

        client = PreModeration(account='my_account', debug=False)

        body = {
            "adProgram": "SPONSORED_DISPLAY",
            "locale": "fr-FR",
            "textComponents": [
                {"componentType": "HEADLINE", "id": "c1",
                 "text": "Offre speciale sur les baskets"},
            ],
        }

        res = client.post_pre_moderation(body=body)

        for component in res.payload["textComponents"]:
            print(component["id"], component["preModerationStatus"])
            for violation in component["policyViolations"]:
                print("  ", violation["name"], violation["policyDescription"])

    ### Example with an image

    .. code-block:: python

        body = {
            "adProgram": "SPONSORED_DISPLAY",
            "locale": "fr-FR",
            "imageComponents": [
                {"componentType": "OTHER_IMAGE", "id": "i1",
                 "url": "https://example.com/banner.jpg",
                 "landingPage": "https://example.com"},
            ],
        }

        res = client.post_pre_moderation(body=body)
