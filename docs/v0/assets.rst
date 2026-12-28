Asset library
=============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/creative-asset-library
    * - **Specification**
      - `https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/creative-asset-library/creative-asset-library-openapi.yaml <https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/creative-asset-library/creative-asset-library-openapi.yaml>`_
    * - **Class**
      - ``ad_api.api.creative_assets.CreativeAssets``

Asset library operations.

.. autoclass:: ad_api.api.creative_assets.CreativeAssets
   :noindex:
   :no-members:

.. _assets-get-asset:

get_asset
---------

GET /assets -- getAsset

Retrieves an asset.

.. automethod:: ad_api.api.creative_assets.CreativeAssets.get_asset
   :noindex:

.. _assets-get-batch-register-status:

get_batch_register_status
-------------------------

GET /assets/batchRegister/{requestId} -- getAssetsBatchRegister

Retrieves the status of the batch asset registration request.

.. automethod:: ad_api.api.creative_assets.CreativeAssets.get_batch_register_status
   :noindex:

.. _assets-batch-register-assets:

batch_register_assets
---------------------

POST /assets/batchRegister -- assetsBatchRegister

Batch registers uploaded assets.

.. automethod:: ad_api.api.creative_assets.CreativeAssets.batch_register_assets
   :noindex:

.. _assets-register-asset:

register_asset
--------------

POST /assets/register -- registerAsset

Registers an uploaded asset.

.. automethod:: ad_api.api.creative_assets.CreativeAssets.register_asset
   :noindex:

.. _assets-upload-asset:

upload_asset
------------

POST /assets/upload -- getUploadLocation

Creates an upload location.

.. automethod:: ad_api.api.creative_assets.CreativeAssets.upload_asset
   :noindex:

.. _assets-search-assets:

search_assets
-------------

POST /assets/search -- searchAssets

Searches assets.

.. automethod:: ad_api.api.creative_assets.CreativeAssets.search_assets
   :noindex:
