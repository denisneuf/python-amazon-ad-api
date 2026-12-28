Marketing Mix Modeling
======================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/marketing-mix-modeling
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/MarketingMixModeling_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/MarketingMixModeling_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.marketing_mix_modeling.MarketingMixModeling``

Marketing Mix Modeling provides aggregated Amazon sales and media performance signals for building MMM datasets: brand groups, campaigns and products behind each group, per-group overrides, and asynchronous reports returning signed urls.

.. autoclass:: ad_api.api.marketing_mix_modeling.MarketingMixModeling
   :noindex:
   :no-members:

.. _marketing-mix-modeling-brand-group-overrides:

Brand Group Overrides
---------------------

Brand Group Overrides creates, lists, and deletes overrides that force a product or campaign in or out of a brand group report.

.. _marketing-mix-modeling-create-brand-group-overrides:

create_brand_group_overrides
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /mmm/v1/brandGroupOverrides -- createMmmBrandGroupOverrides

.. automethod:: ad_api.api.marketing_mix_modeling.MarketingMixModeling.create_brand_group_overrides
   :noindex:

.. _marketing-mix-modeling-delete-brand-group-overrides:

delete_brand_group_overrides
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /mmm/v1/brandGroupOverrides/delete -- deleteMmmBrandGroupOverrides

.. automethod:: ad_api.api.marketing_mix_modeling.MarketingMixModeling.delete_brand_group_overrides
   :noindex:

.. _marketing-mix-modeling-list-brand-group-overrides:

list_brand_group_overrides
~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /mmm/v1/brandGroupOverrides/list -- listMmmBrandGroupOverrides

.. automethod:: ad_api.api.marketing_mix_modeling.MarketingMixModeling.list_brand_group_overrides
   :noindex:

.. _marketing-mix-modeling-brand-groups:

Brand Groups
------------

Brand Groups lists the brand groups available to the advertiser, and the campaigns and products (ASINs) belonging to each group.

.. _marketing-mix-modeling-list-brand-groups:

list_brand_groups
~~~~~~~~~~~~~~~~~

POST /mmm/v1/brandGroups/list -- listMmmBrandGroups

.. automethod:: ad_api.api.marketing_mix_modeling.MarketingMixModeling.list_brand_groups
   :noindex:

.. _marketing-mix-modeling-get-brand-group-campaigns:

get_brand_group_campaigns
~~~~~~~~~~~~~~~~~~~~~~~~~

GET /mmm/v1/brandGroups/{brandGroupId}/campaigns -- getMmmBrandGroupCampaigns

.. automethod:: ad_api.api.marketing_mix_modeling.MarketingMixModeling.get_brand_group_campaigns
   :noindex:

.. _marketing-mix-modeling-get-brand-group-products:

get_brand_group_products
~~~~~~~~~~~~~~~~~~~~~~~~

GET /mmm/v1/brandGroups/{brandGroupId}/products -- getMmmBrandGroupProducts

.. automethod:: ad_api.api.marketing_mix_modeling.MarketingMixModeling.get_brand_group_products
   :noindex:

.. _marketing-mix-modeling-reports:

Reports
-------

MMM Reports requests, lists, retrieves, and deletes asynchronous Marketing Mix Modeling reports that return signed download urls.

.. _marketing-mix-modeling-create-report:

create_report
~~~~~~~~~~~~~

POST /mmm/v1/reports -- createMmmReport

.. automethod:: ad_api.api.marketing_mix_modeling.MarketingMixModeling.create_report
   :noindex:

.. _marketing-mix-modeling-list-reports:

list_reports
~~~~~~~~~~~~

POST /mmm/v1/reports/list -- listMmmReports

.. automethod:: ad_api.api.marketing_mix_modeling.MarketingMixModeling.list_reports
   :noindex:

.. _marketing-mix-modeling-delete-report:

delete_report
~~~~~~~~~~~~~

DELETE /mmm/v1/reports/{reportId} -- deleteMmmReport

.. automethod:: ad_api.api.marketing_mix_modeling.MarketingMixModeling.delete_report
   :noindex:

.. _marketing-mix-modeling-get-report:

get_report
~~~~~~~~~~

GET /mmm/v1/reports/{reportId} -- getMmmReport

.. automethod:: ad_api.api.marketing_mix_modeling.MarketingMixModeling.get_report
   :noindex:
