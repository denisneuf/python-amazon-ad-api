Conversions
===========

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-conversion-builder
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/ConversionsAPI_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/ConversionsAPI_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.dsp.conversions.DspConversions``

Conversions operations.

.. autoclass:: ad_api.api.dsp.conversions.DspConversions
   :noindex:
   :no-members:

.. _dsp-conversions-amazon-ad-tag:

Amazon Ad Tag
-------------

.. _dsp-conversions-list-ad-tag-events:

list_ad_tag_events
~~~~~~~~~~~~~~~~~~

GET /accounts/{accountId}/dsp/adTagEvents/{adTagId}/list -- dspAmazonAdTagGetEventsByAdTagId

Gets a list of available event metadata for the given ad tag.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.list_ad_tag_events
   :noindex:

.. _dsp-conversions-get-amazon-ad-tag:

get_amazon_ad_tag
~~~~~~~~~~~~~~~~~

GET /accounts/{accountId}/dsp/amazonAdTag -- dspAmazonAdTagGetAdTagByAdvertiserId

Gets an Amazon Ad Tag for a given advertiser.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.get_amazon_ad_tag
   :noindex:

.. _dsp-conversions-conversion-order-association:

Conversion Order Association
----------------------------

.. _dsp-conversions-batch-get-conversion-associations:

batch_get_conversion_associations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /accounts/{accountId}/dsp/batchOrders/conversionDefinitionAssociations -- dspAmazonBatchGetConversionDefinitionsForOrders

Retrieve associated conversion definitions for orders.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.batch_get_conversion_associations
   :noindex:

.. _dsp-conversions-get-order-conversion-associations:

get_order_conversion_associations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /accounts/{accountId}/dsp/orders/{orderId}/conversionDefinitionAssociations -- dspAmazonGetAssociatedConversionDefinitionsForOrder

Retrieve associated conversion definitions for an order.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.get_order_conversion_associations
   :noindex:

.. _dsp-conversions-create-order-conversion-associations:

create_order_conversion_associations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /accounts/{accountId}/dsp/orders/{orderId}/conversionDefinitionAssociations -- dspAmazonUpdateAssociatedConversionDefinitionsForOrder

Associate/Dissociate conversion definitions to an order.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.create_order_conversion_associations
   :noindex:

.. _dsp-conversions-amazon-conversion-definitions:

Amazon Conversion Definitions
-----------------------------

.. _dsp-conversions-create-conversion-definitions:

create_conversion_definitions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /accounts/{accountId}/dsp/conversionDefinitions -- dspAmazonCreateConversionDefinitions

Batch create conversion definitions.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.create_conversion_definitions
   :noindex:

.. _dsp-conversions-update-conversion-definitions:

update_conversion_definitions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

PUT /accounts/{accountId}/dsp/conversionDefinitions -- dspAmazonUpdateConversionDefinitions

Batch update conversion definitions.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.update_conversion_definitions
   :noindex:

.. _dsp-conversions-list-conversion-definitions:

list_conversion_definitions
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /accounts/{accountId}/dsp/conversionDefinitions/list -- dspAmazonListConversionDefinitions

Retrieve a list of conversion definitions based on filters.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.list_conversion_definitions
   :noindex:

.. _dsp-conversions-data-deletion-requests:

Data Deletion Requests
----------------------

.. _dsp-conversions-delete-conversion-definitions:

delete_conversion_definitions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /accounts/{accountId}/dsp/conversionDefinitions/delete -- dspAmazonDeletionRequest

Deletes existing event data associated with user(s).

.. automethod:: ad_api.api.dsp.conversions.DspConversions.delete_conversion_definitions
   :noindex:

.. _dsp-conversions-conversion-event-data:

Conversion Event Data
---------------------

.. _dsp-conversions-import-conversion-event-data:

import_conversion_event_data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /accounts/{accountId}/dsp/conversionDefinitions/eventData -- dspAmazonIngestConversionData

Import conversion event data.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.import_conversion_event_data
   :noindex:

.. _dsp-conversions-conversion-ad-tag-association:

Conversion Ad Tag Association
-----------------------------

.. _dsp-conversions-get-ad-tag-event-associations:

get_ad_tag_event_associations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /accounts/{accountId}/dsp/conversionDefinitions/{conversionDefinitionId}/adTagEventAssociations -- dspAmazonGetAdTagAssociatedEvent

Retrieve associated Amazon adTag event for a ConversionDefinition.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.get_ad_tag_event_associations
   :noindex:

.. _dsp-conversions-create-ad-tag-event-associations:

create_ad_tag_event_associations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /accounts/{accountId}/dsp/conversionDefinitions/{conversionDefinitionId}/adTagEventAssociations -- dspAmazonUpdateAdTagAssociatedEvent

Associate/Dissociate an Amazon adTag event to a ConversionDefinition.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.create_ad_tag_event_associations
   :noindex:

.. _dsp-conversions-apps:

Apps
----

.. _dsp-conversions-get-mmp-app-registration:

get_mmp_app_registration
~~~~~~~~~~~~~~~~~~~~~~~~

GET /accounts/{accountId}/dsp/conversionDefinitions/{conversionDefinitionId}/mobileMeasurementPartnerAppRegistration -- dspAmazonGetAssociatedMobileAppForConversionDefinition

Retrieve associated Mobile Measurement Partner App for a ConversionDefinition.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.get_mmp_app_registration
   :noindex:

.. _dsp-conversions-create-mmp-registrations:

create_mmp_registrations
~~~~~~~~~~~~~~~~~~~~~~~~

POST /accounts/{accountId}/dsp/mobileMeasurementPartners -- dspAmazonBatchCreateMobileMeasurementPartnerAppRegistration

Create a new Mobile Measurement Partner app registration.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.create_mmp_registrations
   :noindex:

.. _dsp-conversions-update-mmp-registrations:

update_mmp_registrations
~~~~~~~~~~~~~~~~~~~~~~~~

PUT /accounts/{accountId}/dsp/mobileMeasurementPartners -- dspAmazonBatchUpdateMobileMeasurementPartnerAppRegistration

Update a Mobile Measurement Partner app registration.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.update_mmp_registrations
   :noindex:

.. _dsp-conversions-delete-mmp-registrations:

delete_mmp_registrations
~~~~~~~~~~~~~~~~~~~~~~~~

POST /accounts/{accountId}/dsp/mobileMeasurementPartners/delete -- dspAmazonDeleteMeasurementPartnerAppRegistrations

Marks a Mobile Measurement Partner app registration as deleted.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.delete_mmp_registrations
   :noindex:

.. _dsp-conversions-list-mmp-registrations:

list_mmp_registrations
~~~~~~~~~~~~~~~~~~~~~~

POST /accounts/{accountId}/dsp/mobileMeasurementPartners/list -- dspAmazonListMobileMeasurementPartnerAppRegistrations

List Mobile Measurement Partner App Registrations.

.. automethod:: ad_api.api.dsp.conversions.DspConversions.list_mmp_registrations
   :noindex:
