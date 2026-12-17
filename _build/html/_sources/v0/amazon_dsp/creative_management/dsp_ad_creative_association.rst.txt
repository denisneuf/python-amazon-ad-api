DSP ad creative association
===========================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-ad-creative-association
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPAdCreativeAssociationAPIV1_prod_3p.json

Which creatives run on which ad group, and their moderation status.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    dsp_ad_creative_association/create_associations
    dsp_ad_creative_association/update_associations
    dsp_ad_creative_association/delete_associations
    dsp_ad_creative_association/list_associations
    dsp_ad_creative_association/list_eligible_creatives
    dsp_ad_creative_association/list_moderations

.. autoclass:: ad_api.api.dsp.DspAdCreativeAssociation
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/adCreatives/associations/adGroups``
         - ``create_associations``
         - ``207``
       * - ``PATCH /dsp/v1/adCreatives/associations/adGroups``
         - ``update_associations``
         - ``207``
       * - ``POST /dsp/v1/adCreatives/associations/adGroups/delete``
         - ``delete_associations``
         - ``207``
       * - ``POST /dsp/v1/adCreatives/associations/adGroups/list``
         - ``list_associations``
         - ``200``
       * - ``POST /dsp/v1/adCreatives/associations/adGroups/eligibleCreatives/list``
         - ``list_eligible_creatives``
         - ``200``
       * - ``POST /dsp/v1/adCreatives/associations/adGroups/moderations/list``
         - ``list_moderations``
         - ``200``

    ### No version in the media types

    These types are fixed names, not versioned:

    - ``vnd.dspadcreativeassocationadgroupresource``

    - ``vnd.dspadcreativeassocationadgrouplisteligiblecreativesresource``

    **Note the spelling.** The contract writes *assocation*, with one ``c``, in
    every route. It is copied as is. Do not correct it: the service answers the
    name it publishes.

    The one exception is ``list_moderations``, whose type is
    ``vnd.dspcreativeAssociationModeration.v1``.

    ### Example

    .. code-block:: python

        from ad_api.api import DspAdCreativeAssociation

        client = DspAdCreativeAssociation(account='my_account', debug=False)

        res = client.list_associations(body={...}, selector='account_id')
