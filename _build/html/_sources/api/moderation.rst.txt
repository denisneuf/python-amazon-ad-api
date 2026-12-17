Moderation
==========


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/moderation
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Moderation_prod_3p.json

Returns the moderation status of an ad that already exists: approved,
rejected, still in progress or failed, and the policy violations behind a
rejection.

Not to be confused with `Pre-moderation <pre_moderation>`: that one checks the
pieces *before* the ad is created and never touches a live ad.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    moderation/post_moderation_results

.. autoclass:: ad_api.api.Moderation
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Request type
         - Response type
       * - ``POST /moderation/results``
         - ``post_moderation_results``
         - ``vnd.moderationresultsrequest.v4.1``
         - ``vnd.moderationresultsresponse.v4.0``

    **The two versions do not match.** The request body is ``v4.1`` and the
    answer is ``v4.0``. They are separate arguments in the method,
    ``request_version`` and ``response_version``, because a single version
    number would break one of the two.

    ### The headers

    ``Amazon-Advertising-API-Scope``, the profile, plus
    ``Amazon-Advertising-API-ClientId``. Both are required by the contract.

    ### The body

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``adProgramType``
         - string
         - **Required.** ``SB_PRODUCT_COLLECTION``, ``SB_STORE_SPOTLIGHT``,
           ``SB_VIDEO``, ``SPONSORED_DISPLAY`` or ``SPONSORED_PRODUCTS``.
       * - ``id``
         - string
         - **Required.** The ad id, from the create routes.
       * - ``idType``
         - string
         - **Required.** ``AD_ID``, the only value the contract has today.
       * - ``maxResults``
         - integer
         - **Required.** One to ten.
       * - ``moderationStatusFilter``
         - list
         - Keep only ``APPROVED``, ``FAILED``, ``IN_PROGRESS`` or
           ``REJECTED``. Up to twenty.
       * - ``versionIdFilter``
         - list
         - Up to two hundred versions of the ad. Empty returns every version.
       * - ``nextToken``
         - string
         - Token from a previous answer.

    The contract only covers Sponsored Brands, Sponsored Products and
    Sponsored Display. A DSP ad does not belong here.

    ### The answer

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``moderationResults``
         - array
         - One entry per version of the ad.
       * - ``nextToken``
         - string
         - ``null`` when everything fit in one answer.

    Each result carries ``id``, ``idType``, ``versionId``,
    ``moderationStatus``, ``policyViolations`` and
    ``componentModerationResults``. The component block has one list per type,
    ``textComponents``, ``imageComponents`` and ``videoComponents``, empty when
    that kind passed. An approved ad answers empty ``policyViolations``.

    ``etaForModeration`` appears while the status is ``IN_PROGRESS``.

    ### Example python

    .. code-block:: python

        from ad_api.api import Moderation

        client = Moderation(account='my_account', debug=False)

        body = {
            "adProgramType": "SPONSORED_PRODUCTS",
            "id": "999999999999999",
            "idType": "AD_ID",
            "maxResults": 10,
        }

        res = client.post_moderation_results(body=body)

        for result in res.payload["moderationResults"]:
            print(result["versionId"], result["moderationStatus"])
            for violation in result["policyViolations"]:
                print("  ", violation["policyDescription"])

    ### Example filtering by status

    .. code-block:: python

        body = {
            "adProgramType": "SPONSORED_DISPLAY",
            "id": "999999999999999",
            "idType": "AD_ID",
            "maxResults": 10,
            "moderationStatusFilter": ["REJECTED"],
        }

        res = client.post_moderation_results(body=body)
