Data provider
=============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/data-provider/openapi
    * - **Specification**
      - `https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/data-provider/openapi.yaml <https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/data-provider/openapi.yaml>`_
    * - **Class**
      - ``ad_api.api.record_management.RecordManagement``

Record management operations.

.. autoclass:: ad_api.api.record_management.RecordManagement
   :noindex:
   :no-members:

.. _record-management-add-or-remove-records:

Add or remove records
---------------------

.. _record-management-patch-audience:

patch_audience
~~~~~~~~~~~~~~

PATCH /v2/dp/audience

.. automethod:: ad_api.api.record_management.RecordManagement.patch_audience
   :noindex:

.. _record-management-metadata:

Metadata
--------

.. _record-management-create-audience-metadata:

create_audience_metadata
~~~~~~~~~~~~~~~~~~~~~~~~

POST /v2/dp/audiencemetadata/

.. automethod:: ad_api.api.record_management.RecordManagement.create_audience_metadata
   :noindex:

.. _record-management-update-audience-metadata:

update_audience_metadata
~~~~~~~~~~~~~~~~~~~~~~~~

PUT /v2/dp/audiencemetadata/{audienceId}

.. automethod:: ad_api.api.record_management.RecordManagement.update_audience_metadata
   :noindex:

.. _record-management-get-audience-metadata:

get_audience_metadata
~~~~~~~~~~~~~~~~~~~~~

GET /v2/dp/audiencemetadata/{audienceId}

.. automethod:: ad_api.api.record_management.RecordManagement.get_audience_metadata
   :noindex:

.. _record-management-user-deletion:

User deletion
-------------

.. _record-management-patch-users:

patch_users
~~~~~~~~~~~

PATCH /v2/dp/users

.. automethod:: ad_api.api.record_management.RecordManagement.patch_users
   :noindex:
