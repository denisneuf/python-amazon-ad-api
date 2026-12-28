V3 Campaign Migration
=====================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/openapi/prod#tag/Migration
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-brands/4-0/openapi.json
    * - **Class**
      - ``ad_api.api.sb.migration.Migration``

.. autoclass:: ad_api.api.sb.migration.Migration
   :noindex:
   :no-members:

.. _v4-start-migration-job:

start_migration_job
-------------------

POST /sb/v4/legacyCampaigns/migrationJob -- StartMigrationJob

Starts a migration job.

.. automethod:: ad_api.api.sb.migration.Migration.start_migration_job
   :noindex:

.. _v4-migration-job-results:

migration_job_results
---------------------

POST /sb/v4/legacyCampaigns/migrationJob/results -- MigrationJobResults

Returns migration job results.

.. automethod:: ad_api.api.sb.migration.Migration.migration_job_results
   :noindex:

.. _v4-migration-job-status:

migration_job_status
--------------------

POST /sb/v4/legacyCampaigns/migrationJob/status -- MigrationJobStatus

Returns migration job status.

.. automethod:: ad_api.api.sb.migration.Migration.migration_job_status
   :noindex:

.. _v4-overall-migration-results:

overall_migration_results
-------------------------

POST /sb/v4/legacyCampaigns/overallMigrationResults -- MigrationResults

Returns overall migration results.

.. automethod:: ad_api.api.sb.migration.Migration.overall_migration_results
   :noindex: