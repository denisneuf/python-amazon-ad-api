Custom Models
=============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-cloud/custom-models
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AMCCustomModels_prod_3p.json


The AMC Custom Models API (also referred to as Model-based Audiences) allows creating and managing
trained models, input channels, modeled datasets, data exports, and inference jobs for generating
rule-based audiences.

All endpoints require the ``Amazon-Marketing-Cloud-InstanceId`` query parameter
and the ``Amazon-Advertising-API-ClientId`` header.

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    custom_models/create_ml_data_export
    custom_models/list_ml_data_exports
    custom_models/get_ml_data_export
    custom_models/create_ml_input_channel
    custom_models/list_ml_input_channels
    custom_models/get_ml_input_channel
    custom_models/delete_ml_input_channel
    custom_models/create_modeled_dataset
    custom_models/list_modeled_datasets
    custom_models/get_modeled_dataset
    custom_models/delete_modeled_dataset
    custom_models/create_modeled_dataset_upload_job
    custom_models/list_modeled_dataset_upload_jobs
    custom_models/get_modeled_dataset_upload_job
    custom_models/create_trained_model
    custom_models/list_trained_models
    custom_models/get_trained_model
    custom_models/delete_trained_model
    custom_models/cancel_trained_model
    custom_models/create_trained_model_inference_job
    custom_models/list_trained_model_inference_jobs
    custom_models/get_trained_model_inference_job
    custom_models/cancel_trained_model_inference_job

.. autoclass:: ad_api.api.amc.CustomModels
    :noindex:

    ### Example listing trained models

    .. code-block:: python

        import logging
        from ad_api.api.amc import CustomModels

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s:%(levelname)s:%(message)s"
        )

        def list_trained_models(instance_id: str):

            try:

                result = CustomModels(debug=True).list_trained_models(
                    amazon_marketing_cloud_instance_id=instance_id
                )

                logging.info(result)

            except Exception as error:
                logging.info(error)

        if __name__ == '__main__':

            list_trained_models("amc-instance-test-12345")