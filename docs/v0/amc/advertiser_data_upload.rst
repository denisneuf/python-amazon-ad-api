Advertiser data upload
=======================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amc-advertiser-data-upload
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdvertiserDataUpload_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdvertiserDataUpload_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload``

Advertiser data upload operations.

.. autoclass:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload
   :noindex:
   :no-members:

.. _amc-advertiser-data-upload-data-set:

Data Set
--------

.. _amc-advertiser-data-upload-create-data-set:

create_data_set
~~~~~~~~~~~~~~~

POST /amc/advertiserData/{instanceId}/dataSets -- CreateDataSet

Creates a new data set.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.create_data_set
   :noindex:

.. _amc-advertiser-data-upload-list-data-sets:

list_data_sets
~~~~~~~~~~~~~~

POST /amc/advertiserData/{instanceId}/dataSets/list -- ListDataSets

Returns a list of data sets.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.list_data_sets
   :noindex:

.. _amc-advertiser-data-upload-delete-data-set:

delete_data_set
~~~~~~~~~~~~~~~

DELETE /amc/advertiserData/{instanceId}/dataSets/{dataSetId} -- DeleteDataSet

Deletes the requested data set.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.delete_data_set
   :noindex:

.. _amc-advertiser-data-upload-get-data-set:

get_data_set
~~~~~~~~~~~~

GET /amc/advertiserData/{instanceId}/dataSets/{dataSetId} -- GetDataSet

Gets the requested data set.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.get_data_set
   :noindex:

.. _amc-advertiser-data-upload-update-data-set:

update_data_set
~~~~~~~~~~~~~~~

PUT /amc/advertiserData/{instanceId}/dataSets/{dataSetId} -- UpdateDataSet

Updates the requested data set.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.update_data_set
   :noindex:

.. _amc-advertiser-data-upload-data-set-column:

Data Set Column
---------------

.. _amc-advertiser-data-upload-add-column-to-data-set:

add_column_to_data_set
~~~~~~~~~~~~~~~~~~~~~~

POST /amc/advertiserData/{instanceId}/dataSets/{dataSetId}/columns -- AddColumnToDataSet

Adds a column to the data set.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.add_column_to_data_set
   :noindex:

.. _amc-advertiser-data-upload-delete-column-from-data-set:

delete_column_from_data_set
~~~~~~~~~~~~~~~~~~~~~~~~~~~

DELETE /amc/advertiserData/{instanceId}/dataSets/{dataSetId}/columns/{columnName} -- DeleteColumnFromDataSet

Deletes a column from the data set.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.delete_column_from_data_set
   :noindex:

.. _amc-advertiser-data-upload-update-column-in-data-set:

update_column_in_data_set
~~~~~~~~~~~~~~~~~~~~~~~~~

PUT /amc/advertiserData/{instanceId}/dataSets/{dataSetId}/columns/{columnName} -- UpdateColumnInDataSet

Updates a column in the data set.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.update_column_in_data_set
   :noindex:

.. _amc-advertiser-data-upload-upload:

Upload
------

.. _amc-advertiser-data-upload-list-uploads:

list_uploads
~~~~~~~~~~~~

POST /amc/advertiserData/{instanceId}/uploads/list -- ListUploads

Returns a list of uploads.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.list_uploads
   :noindex:

.. _amc-advertiser-data-upload-create-upload:

create_upload
~~~~~~~~~~~~~

POST /amc/advertiserData/{instanceId}/uploads/{dataSetId} -- CreateUpload

Creates a new upload.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.create_upload
   :noindex:

.. _amc-advertiser-data-upload-get-upload:

get_upload
~~~~~~~~~~

GET /amc/advertiserData/{instanceId}/uploads/{dataSetId}/{uploadId} -- GetUpload

Gets the requested upload.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.get_upload
   :noindex:

.. _amc-advertiser-data-upload-user-deletion-request:

User Deletion Request
---------------------

.. _amc-advertiser-data-upload-create-user-deletion-request:

create_user_deletion_request
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/advertiserData/{instanceId}/userDeletionRequest -- CreateUserDeletionRequest

Creates a new user deletion request.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.create_user_deletion_request
   :noindex:

.. _amc-advertiser-data-upload-list-user-deletion-requests:

list_user_deletion_requests
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/advertiserData/{instanceId}/userDeletionRequest/list -- ListUserDeletionRequests

Returns a list of user deletion requests.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.list_user_deletion_requests
   :noindex:

.. _amc-advertiser-data-upload-get-user-deletion-request:

get_user_deletion_request
~~~~~~~~~~~~~~~~~~~~~~~~~

GET /amc/advertiserData/{instanceId}/userDeletionRequest/{userDeletionRequestId} -- GetUserDeletionRequest

Gets the requested user deletion request.

.. automethod:: ad_api.api.amc.advertiser_data_upload.AdvertiserDataUpload.get_user_deletion_request
   :noindex: