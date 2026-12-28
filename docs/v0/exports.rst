Exports
=======

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/exports
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIExports_prod_3p.json
    * - **Class**
      - ``ad_api.api.Exports``

Exports operations.

.. autoclass:: ad_api.api.Exports
   :noindex:
   :no-members:

.. _exports-ads_export:

ads_export
----------

POST /ads/export -- adsExport (media type: application/vnd.adsexport.v1+json)

.. automethod:: ad_api.api.Exports.ads_export
   :noindex:

.. _exports-campaigns_export:

campaigns_export
----------------

POST /campaigns/export -- campaignsExport (media type: application/vnd.campaignsexport.v1+json)

.. automethod:: ad_api.api.Exports.campaigns_export
   :noindex:

.. _exports-adgroups_export:

adgroups_export
---------------

POST /adGroups/export -- adGroupsExport (media type: application/vnd.adgroupsexport.v1+json)

.. automethod:: ad_api.api.Exports.adgroups_export
   :noindex:

.. _exports-targets_export:

targets_export
--------------

POST /targets/export -- targetsExport (media type: application/vnd.targetsexport.v1+json)

.. automethod:: ad_api.api.Exports.targets_export
   :noindex:

.. _exports-get_export:

get_export
----------

GET /exports/{exportId} -- getExport (media type: application/vnd.<type>export.v1+json)

.. automethod:: ad_api.api.Exports.get_export
   :noindex: