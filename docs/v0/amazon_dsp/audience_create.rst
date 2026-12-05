Audience Create
===============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-audience-create
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/ADSPAudiences_prod_3p.json

The DSP audiences a campaign builds inside Amazon, as opposed to the marketplace
ones the Amazon Ads v1 families use.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    audience_create/create_audiences

.. autoclass:: ad_api.api.dsp.DspAudienceCreate
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/audiences``
         - ``create_audiences``
         - ``207``

    ### Two media types, two names

    The request goes in as ``vnd.dspaudiences`` and comes back as
    **``vnd.dspaudiencesresponse``**. Both are built from ``version``, which
    defaults to ``1``.

    ### The advertiser is a query parameter

    ``advertiserId`` is **required and goes in the query**, not in a header: the
    method takes it as its first argument. ``ClientId`` is required; ``Scope`` and
    ``AccountId`` are optional.

    ### Example

    .. code-block:: python

        from ad_api.api import DspAudienceCreate

        client = DspAudienceCreate(account='my_account', debug=False)

        res = client.create_audiences('<advertiserId>', body={...})
