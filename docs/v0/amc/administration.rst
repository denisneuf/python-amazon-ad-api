AMC Administration
==================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amc-administration
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AMCAdministration_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AMCAdministration_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.amc.administration.Administration``

AMC Administration operations.

.. autoclass:: ad_api.api.amc.administration.Administration
   :noindex:
   :no-members:

.. _amc-administration-amc-accounts:

AMC Accounts
------------

.. _amc-administration-list-accounts:

list_accounts
~~~~~~~~~~~~~

GET /amc/accounts -- AmcpLinkListAmcAccounts

Get a list of AMC Accounts that the user have access to.

.. automethod:: ad_api.api.amc.administration.Administration.list_accounts
   :noindex:

.. _amc-administration-collaboration-instance-management:

Collaboration instance management
---------------------------------

.. _amc-administration-get-instance-collaboration:

get_instance_collaboration
~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /amc/instances/{instanceId}/collaboration -- getInstanceCollaboration

Gets the collaboration metadata for the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.get_instance_collaboration
   :noindex:

.. _amc-administration-create-collaboration-id-mapping-table:

create_collaboration_id_mapping_table
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/instances/{instanceId}/collaboration/idmappingtables -- createCollaborationIdMappingTable

Creates an ID Mapping Table in the requested AMC instance collaboration and starts the job to populate it.

.. automethod:: ad_api.api.amc.administration.Administration.create_collaboration_id_mapping_table
   :noindex:

.. _amc-administration-list-collaboration-id-mapping-tables:

list_collaboration_id_mapping_tables
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/instances/{instanceId}/collaboration/idmappingtables/list -- listCollaborationIdMappingTables

Lists the ID mapping tables in the collaboration in the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.list_collaboration_id_mapping_tables
   :noindex:

.. _amc-administration-delete-collaboration-id-mapping-table:

delete_collaboration_id_mapping_table
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

DELETE /amc/instances/{instanceId}/collaboration/idmappingtables/{idMappingTableId} -- deleteCollaborationIdMappingTable

Deletes the given ID Mapping Table in the collaboration for the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.delete_collaboration_id_mapping_table
   :noindex:

.. _amc-administration-get-collaboration-id-mapping-job-for-tracking-id:

get_collaboration_id_mapping_job_for_tracking_id
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /amc/instances/{instanceId}/collaboration/idmappingtables/{idMappingTableId}/jobTracker/{trackingId} -- getCollaborationIdMappingJobForTrackingId

Retrieves the ID mapping workflow job associated to the tracking ID.

.. automethod:: ad_api.api.amc.administration.Administration.get_collaboration_id_mapping_job_for_tracking_id
   :noindex:

.. _amc-administration-list-collaboration-id-mapping-jobs:

list_collaboration_id_mapping_jobs
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/instances/{instanceId}/collaboration/idmappingtables/{idMappingTableId}/jobs/list -- listCollaborationIdMappingJobs

Lists the ID mapping jobs associated to the ID mapping table.

.. automethod:: ad_api.api.amc.administration.Administration.list_collaboration_id_mapping_jobs
   :noindex:

.. _amc-administration-get-collaboration-id-mapping-job:

get_collaboration_id_mapping_job
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /amc/instances/{instanceId}/collaboration/idmappingtables/{idMappingTableId}/jobs/{jobId} -- getCollaborationIdMappingJob

Gets the ID mapping job metadata for the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.get_collaboration_id_mapping_job
   :noindex:

.. _amc-administration-refresh-collaboration-id-mapping-table:

refresh_collaboration_id_mapping_table
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/instances/{instanceId}/collaboration/idmappingtables/{idMappingTableId}/refresh -- refreshCollaborationIdMappingTable

Refreshes the data in the given ID Mapping Table in the collaboration for the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.refresh_collaboration_id_mapping_table
   :noindex:

.. _amc-administration-list-collaboration-id-namespaces:

list_collaboration_id_namespaces
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/instances/{instanceId}/collaboration/idnamespaces/list -- listCollaborationIdNamespaces

Lists the ID namespaces associated to the collaboration in the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.list_collaboration_id_namespaces
   :noindex:

.. _amc-administration-create-collaboration:

create_collaboration
~~~~~~~~~~~~~~~~~~~~

POST /amc/instances/{instanceId}/collaborations -- createCollaboration

Creates a collaboration in AWS Clean Rooms for this AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.create_collaboration
   :noindex:

.. _amc-administration-update-collaboration-customer:

update_collaboration_customer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

PUT /amc/instances/{instanceId}/collaborations/{collaborationId}/acrCustomer -- updateCollaborationCustomer

Update customer member in the collaboration.

.. automethod:: ad_api.api.amc.administration.Administration.update_collaboration_customer
   :noindex:

.. _amc-administration-add-collaboration-customer-partners:

add_collaboration_customer_partners
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/instances/{instanceId}/collaborations/{collaborationId}/acrCustomerPartners -- addCollaborationCustomerPartners

Add one or more customer partners to the collaboration.

.. automethod:: ad_api.api.amc.administration.Administration.add_collaboration_customer_partners
   :noindex:

.. _amc-administration-update-collaboration-customer-partners:

update_collaboration_customer_partners
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

PUT /amc/instances/{instanceId}/collaborations/{collaborationId}/acrCustomerPartners -- updateCollaborationCustomerPartners

Update one or more customer partners in the collaboration.

.. automethod:: ad_api.api.amc.administration.Administration.update_collaboration_customer_partners
   :noindex:

.. _amc-administration-delete-collaboration-customer-partner:

delete_collaboration_customer_partner
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

DELETE /amc/instances/{instanceId}/collaborations/{collaborationId}/acrCustomerPartners/{acrCustomerPartnerId} -- deleteCollaborationCustomerPartner

Delete the requested customer partner in the collaboration.

.. automethod:: ad_api.api.amc.administration.Administration.delete_collaboration_customer_partner
   :noindex:

.. _amc-administration-instance-management:

Instance management
-------------------

.. _amc-administration-list-instances:

list_instances
~~~~~~~~~~~~~~

GET /amc/instances -- listInstances

Gets information about all AMC instances.

.. automethod:: ad_api.api.amc.administration.Administration.list_instances
   :noindex:

.. _amc-administration-create-instance:

create_instance
~~~~~~~~~~~~~~~

POST /amc/instances -- createInstance

Creates a new AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.create_instance
   :noindex:

.. _amc-administration-delete-instance:

delete_instance
~~~~~~~~~~~~~~~

DELETE /amc/instances/{instanceId} -- deleteInstance

Deletes the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.delete_instance
   :noindex:

.. _amc-administration-get-instance:

get_instance
~~~~~~~~~~~~

GET /amc/instances/{instanceId} -- getInstance

Gets information about the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.get_instance
   :noindex:

.. _amc-administration-update-instance:

update_instance
~~~~~~~~~~~~~~~

PUT /amc/instances/{instanceId} -- updateInstance

Updates the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.update_instance
   :noindex:

.. _amc-administration-get-instance-advertisers:

get_instance_advertisers
~~~~~~~~~~~~~~~~~~~~~~~~

GET /amc/instances/{instanceId}/advertisers -- getInstanceAdvertisers

Gets advertisers information about the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.get_instance_advertisers
   :noindex:

.. _amc-administration-list-advertiser-updates:

list_advertiser_updates
~~~~~~~~~~~~~~~~~~~~~~~

GET /amc/instances/{instanceId}/advertisers/updates -- listAdvertiserUpdates

Lists advertiser updates for the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.list_advertiser_updates
   :noindex:

.. _amc-administration-create-advertiser-update:

create_advertiser_update
~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/instances/{instanceId}/advertisers/updates -- createAdvertiserUpdate

Creates a new advertiser update for the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.create_advertiser_update
   :noindex:

.. _amc-administration-get-advertiser-update:

get_advertiser_update
~~~~~~~~~~~~~~~~~~~~~

GET /amc/instances/{instanceId}/advertisers/updates/{updateId} -- getAdvertiserUpdate

Gets the requested advertiser update for the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.get_advertiser_update
   :noindex:

.. _amc-administration-update-instance-customer-aws-account:

update_instance_customer_aws_account
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/instances/{instanceId}/updateCustomerAwsAccount -- updateInstanceCustomerAwsAccountMetadata

Updates customer's AWS account metadata in the requested AMC instance.

.. automethod:: ad_api.api.amc.administration.Administration.update_instance_customer_aws_account
   :noindex: