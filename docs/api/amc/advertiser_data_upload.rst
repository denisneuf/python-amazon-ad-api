AMC Advertiser Data Upload
==========================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-cloud/advertiser-data-upload
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdvertiserDataUpload_prod_3p.json

The AMC Advertiser Data Upload API manages advertiser data sets, columns, uploads, and user deletion requests for AMC instances.

The vendor organizes this family into four sections:

.. list-table::
    :header-rows: 1
    :widths: 30 70

    * - Section
      - Description
    * - `Data Sets <advertiser_data_upload/data_sets.html>`_
      - Create, list, get, update, and delete data sets
    * - `Columns <advertiser_data_upload/columns.html>`_
      - Add, update, and delete columns in data sets
    * - `Uploads <advertiser_data_upload/uploads.html>`_
      - Create, list, and get data set uploads
    * - `User Deletion Requests <advertiser_data_upload/user_deletion_requests.html>`_
      - Create, list, and get user deletion requests

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    advertiser_data_upload/data_sets
    advertiser_data_upload/columns
    advertiser_data_upload/uploads
    advertiser_data_upload/user_deletion_requests

.. autoclass:: ad_api.api.amc.AdvertiserDataUpload
   :members: create_data_set, list_data_sets, delete_data_set, get_data_set, update_data_set, add_column_to_data_set, delete_column_from_data_set, update_column_in_data_set, list_uploads, create_upload, get_upload, create_user_deletion_request, list_user_deletion_requests, get_user_deletion_request
   :member-order: bysource
   :noindex:

    ### Example listing data sets

    .. code-block:: python

        import logging
        from ad_api.api.amc import AdvertiserDataUpload

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s:%(levelname)s:%(message)s"
        )

        def list_data_sets():

            try:

                result = AdvertiserDataUpload(debug=True).list_data_sets(
                    instance_id="your-amc-instance-id",
                    amazon_advertising_api_advertiser_id="your-advertiser-id",
                    amazon_advertising_api_marketplace_id="your-marketplace-id"
                )

                logging.info(result)

            except Exception as error:
                logging.info(error)

        if __name__ == '__main__':

            list_data_sets()