Custom models
=============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amc-custom-models
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AMCCustomModels_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AMCCustomModels_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.amc.custom_models.CustomModels``

Custom models operations.

.. autoclass:: ad_api.api.amc.custom_models.CustomModels
   :noindex:
   :no-members:

.. _amc-custom-models-create-ml-data-export:

create_ml_data_export
---------------------

POST /amc/models/v1/mlDataExports -- createMlDataExportV2

Creates workflow to export ML data for model-based audiences.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.create_ml_data_export
   :noindex:

.. _amc-custom-models-list-ml-data-exports:

list_ml_data_exports
--------------------

POST /amc/models/v1/mlDataExports/list -- listMlDataExportV2

List MlDataExport metadata.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.list_ml_data_exports
   :noindex:

.. _amc-custom-models-get-ml-data-export:

get_ml_data_export
------------------

GET /amc/models/v1/mlDataExports/{mlDataExportId} -- getMlDataExportV2

Get MlDataExport metadata for a given mlDataExportId.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.get_ml_data_export
   :noindex:

.. _amc-custom-models-create-ml-input-channel:

create_ml_input_channel
-----------------------

POST /amc/models/v1/mlInputChannels -- createMlInputChannelV2

Creates workflow to create a MlInputChannel for model-based audiences.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.create_ml_input_channel
   :noindex:

.. _amc-custom-models-list-ml-input-channels:

list_ml_input_channels
----------------------

POST /amc/models/v1/mlInputChannels/list -- listMlInputChannelByInstanceIdV2

List MlInputChannel metadata.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.list_ml_input_channels
   :noindex:

.. _amc-custom-models-get-ml-input-channel:

get_ml_input_channel
--------------------

GET /amc/models/v1/mlInputChannels/{mlInputChannelId} -- getMlInputChannelV2

Get MlInputChannel metadata for a given mlInputChannelId.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.get_ml_input_channel
   :noindex:

.. _amc-custom-models-delete-ml-input-channel:

delete_ml_input_channel
-----------------------

DELETE /amc/models/v1/mlInputChannels/{mlInputChannelId} -- deleteMlInputChannelV2

Delete MlInputChannel metadata for a given mlInputChannelId.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.delete_ml_input_channel
   :noindex:

.. _amc-custom-models-create-modeled-dataset:

create_modeled_dataset
----------------------

POST /amc/models/v1/modeledDatasets -- createModeledDatasetV2

Creates workflow to create a ModeledDataset for model-based audiences.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.create_modeled_dataset
   :noindex:

.. _amc-custom-models-list-modeled-datasets:

list_modeled_datasets
---------------------

POST /amc/models/v1/modeledDatasets/list -- listModeledDatasetV2

List ModeledDataset metadata.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.list_modeled_datasets
   :noindex:

.. _amc-custom-models-get-modeled-dataset:

get_modeled_dataset
-------------------

GET /amc/models/v1/modeledDatasets/{modeledDatasetId} -- getModeledDatasetV2

Get ModeledDataset metadata for a given modeledDatasetId.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.get_modeled_dataset
   :noindex:

.. _amc-custom-models-delete-modeled-dataset:

delete_modeled_dataset
----------------------

DELETE /amc/models/v1/modeledDatasets/{modeledDatasetId} -- deleteModeledDatasetV2

Delete ModeledDataset metadata for a given modeledDatasetId.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.delete_modeled_dataset
   :noindex:

.. _amc-custom-models-create-modeled-dataset-upload-job:

create_modeled_dataset_upload_job
---------------------------------

POST /amc/models/v1/modeledDatasetUploadJobs -- createModeledDatasetUploadJobV2

Creates workflow to create a ModeledDatasetUploadJob for model-based audiences.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.create_modeled_dataset_upload_job
   :noindex:

.. _amc-custom-models-list-modeled-dataset-upload-jobs:

list_modeled_dataset_upload_jobs
--------------------------------

POST /amc/models/v1/modeledDatasetUploadJobs/list -- listModeledDatasetUploadJobV2

List ModeledDatasetUploadJob metadata.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.list_modeled_dataset_upload_jobs
   :noindex:

.. _amc-custom-models-get-modeled-dataset-upload-job:

get_modeled_dataset_upload_job
------------------------------

GET /amc/models/v1/modeledDatasetUploadJobs/{modeledDatasetUploadJobId} -- getModeledDatasetUploadJobV2

Get ModeledDatasetUploadJob metadata for a given modeledDatasetUploadJobId.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.get_modeled_dataset_upload_job
   :noindex:

.. _amc-custom-models-create-trained-model:

create_trained_model
--------------------

POST /amc/models/v1/trainedModels -- createTrainedModelV2

Creates a workflow to create a TrainedModel for model-based audiences.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.create_trained_model
   :noindex:

.. _amc-custom-models-list-trained-models:

list_trained_models
-------------------

POST /amc/models/v1/trainedModels/list -- listTrainedModelsByInstanceIdV2

List TrainedModel metadata.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.list_trained_models
   :noindex:

.. _amc-custom-models-get-trained-model:

get_trained_model
-----------------

GET /amc/models/v1/trainedModels/{trainedModelId} -- getTrainedModelByTrainedModelIdV2

Get TrainedModel metadata for a given trainedModelId.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.get_trained_model
   :noindex:

.. _amc-custom-models-delete-trained-model:

delete_trained_model
--------------------

DELETE /amc/models/v1/trainedModels/{trainedModelId} -- deleteTrainedModelV2

Delete TrainedModel metadata for a given trainedModelId.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.delete_trained_model
   :noindex:

.. _amc-custom-models-cancel-trained-model:

cancel_trained_model
--------------------

POST /amc/models/v1/trainedModels/{trainedModelId}/cancel -- cancelTrainedModelV2

Cancel TrainedModel for a given trainedModelId.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.cancel_trained_model
   :noindex:

.. _amc-custom-models-create-trained-model-inference-job:

create_trained_model_inference_job
----------------------------------

POST /amc/models/v1/trainedModelInferenceJobs -- createTrainedModelInferenceJobV2

Creates workflow to create a TrainedModelInferenceJob for model-based audiences.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.create_trained_model_inference_job
   :noindex:

.. _amc-custom-models-list-trained-model-inference-jobs:

list_trained_model_inference_jobs
---------------------------------

POST /amc/models/v1/trainedModelInferenceJobs/list -- listTrainedModelInferenceJobByInstanceIdV2

List TrainedModelInferenceJob metadata.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.list_trained_model_inference_jobs
   :noindex:

.. _amc-custom-models-get-trained-model-inference-job:

get_trained_model_inference_job
-------------------------------

GET /amc/models/v1/trainedModelInferenceJobs/{trainedModelInferenceJobId} -- getTrainedModelInferenceJobV2

Get TrainedModelInferenceJob metadata for a given trainedModelInferenceJobId.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.get_trained_model_inference_job
   :noindex:

.. _amc-custom-models-cancel-trained-model-inference-job:

cancel_trained_model_inference_job
----------------------------------

POST /amc/models/v1/trainedModelInferenceJobs/{trainedModelInferenceJobId}/cancel -- cancelTrainedModelInferenceJobV2

Cancel TrainedModelInferenceJob for a given trainedModelInferenceJobId.

.. automethod:: ad_api.api.amc.custom_models.CustomModels.cancel_trained_model_inference_job
   :noindex: