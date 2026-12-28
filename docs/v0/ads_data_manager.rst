Ads Data Manager
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/ads-data-manager
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdsDataManager_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdsDataManager_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.AdsDataManager``

Ads Data Manager operations.

.. autoclass:: ad_api.api.AdsDataManager
   :noindex:
   :no-members:

.. _ads-data-manager-audiences:

Audiences
---------

.. _ads-data-manager-list-audience-datasets:

list_audience_datasets
~~~~~~~~~~~~~~~~~~~~~~

GET /adm/audiences -- ListAudienceDatasets

.. automethod:: ad_api.api.AdsDataManager.list_audience_datasets
   :noindex:

.. _ads-data-manager-create-audience-dataset:

create_audience_dataset
~~~~~~~~~~~~~~~~~~~~~~~

POST /adm/audiences -- CreateAudienceDataset

.. automethod:: ad_api.api.AdsDataManager.create_audience_dataset
   :noindex:

.. _ads-data-manager-get-audience-dataset:

get_audience_dataset
~~~~~~~~~~~~~~~~~~~~

GET /adm/audiences/{dataSetId} -- GetAudienceDataset

.. automethod:: ad_api.api.AdsDataManager.get_audience_dataset
   :noindex:

.. _ads-data-manager-ingest-audiences:

ingest_audiences
~~~~~~~~~~~~~~~~

POST /adm/audiences/{dataSetId}/members -- IngestAudiences

Media type: ``application/vnd.admAudiences.v1+json``.

.. automethod:: ad_api.api.AdsDataManager.ingest_audiences
   :noindex:

.. _ads-data-manager-data-rooms:

Data rooms
----------

.. _ads-data-manager-get-dataroom:

get_dataroom
~~~~~~~~~~~~

GET /adm/datarooms -- GetDataroom

.. automethod:: ad_api.api.AdsDataManager.get_dataroom
   :noindex:

.. _ads-data-manager-create-dataroom:

create_dataroom
~~~~~~~~~~~~~~~

POST /adm/datarooms -- CreateDataroom

.. automethod:: ad_api.api.AdsDataManager.create_dataroom
   :noindex:

.. _ads-data-manager-get-dataroom-metadata:

get_dataroom_metadata
~~~~~~~~~~~~~~~~~~~~~

GET /adm/datarooms/metadata -- GetDataroomMetadata

.. automethod:: ad_api.api.AdsDataManager.get_dataroom_metadata
   :noindex:

.. _ads-data-manager-datasets:

Datasets
--------

.. _ads-data-manager-list-dataset-details:

list_dataset_details
~~~~~~~~~~~~~~~~~~~~

POST /adm/datasets/list -- ListDatasetDetails

Media type: ``application/vnd.admmetrics.v1+json``.

.. automethod:: ad_api.api.AdsDataManager.list_dataset_details
   :noindex:

.. _ads-data-manager-delete-dataset:

delete_dataset
~~~~~~~~~~~~~~

DELETE /adm/datasets/{dataSetId} -- DeleteDataset

.. automethod:: ad_api.api.AdsDataManager.delete_dataset
   :noindex:

.. _ads-data-manager-get-dataset-metrics:

get_dataset_metrics
~~~~~~~~~~~~~~~~~~~

GET /adm/datasets/{dataSetId}/metrics -- GetDataSetMetrics

.. automethod:: ad_api.api.AdsDataManager.get_dataset_metrics
   :noindex:

.. _ads-data-manager-get-dataset-aggregates:

get_dataset_aggregates
~~~~~~~~~~~~~~~~~~~~~~

POST /adm/datasets/{dataSetId}/metrics/aggregates -- GetDatasetAggregates

Media type: ``application/vnd.admmetrics.v1+json``.

.. automethod:: ad_api.api.AdsDataManager.get_dataset_aggregates
   :noindex:

.. _ads-data-manager-identity-deletion:

Identity Deletion
-----------------

.. _ads-data-manager-delete-identities:

delete_identities
~~~~~~~~~~~~~~~~~

POST /adm/identities/delete -- DeleteIdentity

.. automethod:: ad_api.api.AdsDataManager.delete_identities
   :noindex:

.. _ads-data-manager-sharing-rules:

Sharing Rules
-------------

.. _ads-data-manager-create-sharing-rule:

create_sharing_rule
~~~~~~~~~~~~~~~~~~~

POST /adm/sharingRules -- CreateSharingRule

.. automethod:: ad_api.api.AdsDataManager.create_sharing_rule
   :noindex:

.. _ads-data-manager-list-sharing-rules:

list_sharing_rules
~~~~~~~~~~~~~~~~~~

POST /adm/sharingRules/list -- ListSharingRules

.. automethod:: ad_api.api.AdsDataManager.list_sharing_rules
   :noindex:

.. _ads-data-manager-revoke-sharing-rule:

revoke_sharing_rule
~~~~~~~~~~~~~~~~~~~

PATCH /adm/sharingRules/{sharingRuleId}/revoke -- RevokeSharingRule

.. automethod:: ad_api.api.AdsDataManager.revoke_sharing_rule
   :noindex:

.. _ads-data-manager-terms:

Terms
-----

.. _ads-data-manager-get-terms:

get_terms
~~~~~~~~~

GET /adm/terms -- GetTerms

.. automethod:: ad_api.api.AdsDataManager.get_terms
   :noindex:

.. _ads-data-manager-set-terms-acceptance:

set_terms_acceptance
~~~~~~~~~~~~~~~~~~~~

PATCH /adm/terms -- SetTermsAcceptance

.. automethod:: ad_api.api.AdsDataManager.set_terms_acceptance
   :noindex:
