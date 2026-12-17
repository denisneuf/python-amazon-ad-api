Conversions
===========


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/conversions
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/ConversionsAPI_prod_3p.json

Ad tags, conversion definitions, event data and mobile measurement partner
registrations, all under ``/accounts/{accountId}/dsp/``.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    dsp_conversions/get_amazon_ad_tag
    dsp_conversions/list_ad_tag_events
    dsp_conversions/create_conversion_definitions
    dsp_conversions/update_conversion_definitions
    dsp_conversions/delete_conversion_definitions
    dsp_conversions/import_conversion_event_data
    dsp_conversions/list_conversion_definitions
    dsp_conversions/get_ad_tag_event_associations
    dsp_conversions/create_ad_tag_event_associations
    dsp_conversions/get_mmp_app_registration
    dsp_conversions/create_mmp_registrations
    dsp_conversions/update_mmp_registrations
    dsp_conversions/delete_mmp_registrations
    dsp_conversions/list_mmp_registrations
    dsp_conversions/get_order_conversion_associations
    dsp_conversions/create_order_conversion_associations
    dsp_conversions/batch_get_conversion_associations


.. list-table::
    :header-rows: 1
    :widths: 10 30 30 30

    * - Method
      - Endpoint
      - Parameters
      - Python
    * - GET
      - ``.../dsp/amazonAdTag``
      - ``accountId`` (path)
      - :meth:`ad_api.api.dsp.DspConversions.get_amazon_ad_tag`
    * - GET
      - ``.../dsp/adTagEvents/{adTagId}/list``
      - ``accountId``, ``adTagId`` (path), ``maxResults``, ``nextToken``
      - :meth:`ad_api.api.dsp.DspConversions.list_ad_tag_events`
    * - POST
      - ``.../dsp/conversionDefinitions``
      - ``accountId`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.create_conversion_definitions`
    * - PUT
      - ``.../dsp/conversionDefinitions``
      - ``accountId`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.update_conversion_definitions`
    * - POST
      - ``.../dsp/conversionDefinitions/delete``
      - ``accountId`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.delete_conversion_definitions`
    * - POST
      - ``.../dsp/conversionDefinitions/eventData``
      - ``accountId`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.import_conversion_event_data`
    * - POST
      - ``.../dsp/conversionDefinitions/list``
      - ``accountId`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.list_conversion_definitions`
    * - GET
      - ``.../{id}/adTagEventAssociations``
      - ``accountId``, ``id`` (path)
      - :meth:`ad_api.api.dsp.DspConversions.get_ad_tag_event_associations`
    * - POST
      - ``.../{id}/adTagEventAssociations``
      - ``accountId``, ``id`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.create_ad_tag_event_associations`
    * - GET
      - ``.../{id}/mobileMeasurementPartnerAppRegistration``
      - ``accountId``, ``id`` (path)
      - :meth:`ad_api.api.dsp.DspConversions.get_mmp_app_registration`
    * - POST
      - ``.../dsp/mobileMeasurementPartners``
      - ``accountId`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.create_mmp_registrations`
    * - PUT
      - ``.../dsp/mobileMeasurementPartners``
      - ``accountId`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.update_mmp_registrations`
    * - POST
      - ``.../dsp/mobileMeasurementPartners/delete``
      - ``accountId`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.delete_mmp_registrations`
    * - POST
      - ``.../dsp/mobileMeasurementPartners/list``
      - ``accountId`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.list_mmp_registrations`
    * - GET
      - ``.../orders/{orderId}/conversionDefinitionAssociations``
      - ``accountId``, ``orderId`` (path)
      - :meth:`ad_api.api.dsp.DspConversions.get_order_conversion_associations`
    * - POST
      - ``.../orders/{orderId}/conversionDefinitionAssociations``
      - ``accountId``, ``orderId`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.create_order_conversion_associations`
    * - POST
      - ``.../batchOrders/conversionDefinitionAssociations``
      - ``accountId`` (path), body
      - :meth:`ad_api.api.dsp.DspConversions.batch_get_conversion_associations`

.. autoclass:: ad_api.api.dsp.DspConversions
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``GET .../dsp/amazonAdTag``
         - ``get_amazon_ad_tag``
         - ``200``
       * - ``GET .../dsp/adTagEvents/{adTagId}/list``
         - ``list_ad_tag_events``
         - ``200``
       * - ``POST .../dsp/conversionDefinitions``
         - ``create_conversion_definitions``
         - ``207``
       * - ``PUT .../dsp/conversionDefinitions``
         - ``update_conversion_definitions``
         - ``207``
       * - ``POST .../dsp/conversionDefinitions/delete``
         - ``delete_conversion_definitions``
         - ``207``
       * - ``POST .../dsp/conversionDefinitions/eventData``
         - ``import_conversion_event_data``
         - ``207``
       * - ``POST .../dsp/conversionDefinitions/list``
         - ``list_conversion_definitions``
         - ``200``
       * - ``GET .../{id}/adTagEventAssociations``
         - ``get_ad_tag_event_associations``
         - ``200``
       * - ``POST .../{id}/adTagEventAssociations``
         - ``create_ad_tag_event_associations``
         - ``200``
       * - ``GET .../{id}/mobileMeasurementPartnerAppRegistration``
         - ``get_mmp_app_registration``
         - ``200``
       * - ``POST .../dsp/mobileMeasurementPartners``
         - ``create_mmp_registrations``
         - ``207``
       * - ``PUT .../dsp/mobileMeasurementPartners``
         - ``update_mmp_registrations``
         - ``207``
       * - ``POST .../dsp/mobileMeasurementPartners/delete``
         - ``delete_mmp_registrations``
         - ``200``
       * - ``POST .../dsp/mobileMeasurementPartners/list``
         - ``list_mmp_registrations``
         - ``200``
       * - ``GET .../orders/{orderId}/conversionDefinitionAssociations``
         - ``get_order_conversion_associations``
         - ``200``
       * - ``POST .../orders/{orderId}/conversionDefinitionAssociations``
         - ``create_order_conversion_associations``
         - ``207``
       * - ``POST .../batchOrders/conversionDefinitionAssociations``
         - ``batch_get_conversion_associations``
         - ``200``

    ``...`` is ``/accounts/{accountId}`` in every row.

    ### 207 is the usual answer

    The bulk routes do not answer 200: they answer **207** with one result per
    item, which is why a single failure does not sink the whole call. Check each
    entry, not the outer status.

    Two exceptions worth knowing: ``create_ad_tag_event_associations`` answers
    200 although it is a bulk write, and the **delete of the mobile measurement
    partner registrations answers 200** while its create and update answer 207.

    ### The headers and the account

    ``Amazon-Advertising-API-ClientId`` is the **only required** header.
    ``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-AccountId`` are optional,
    and some routes also accept ``Amazon-Ads-Manager-Account-ID``. The account
    itself goes **in the path** on every route, which is why each method takes
    ``accountId`` as its first argument.

    ### Several versions in one route

    Conversion definitions accept ``v1`` and ``v2``, and the order associations
    accept ``v1``, ``v2`` and ``v3``. ``version`` picks the media type, and the
    answer follows: on the order associations, ``3`` answers
    ``dspcampaignconversionassociation`` and 1 or 2 answer
    ``dsporderconversionassociation``.

    ### Example

    .. code-block:: python

        from ad_api.api import DspConversions

        client = DspConversions(account='my_account', debug=False)

        res = client.list_conversion_definitions('<accountId>', body={...})
        tags = client.list_ad_tag_events('<accountId>', '<adTagId>', maxResults=50)