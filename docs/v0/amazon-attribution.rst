Amazon Attribution
==================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-attribution-prod-3p
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAttribution_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAttribution_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.attribution.Attribution``

Amazon Attribution operations.

.. autoclass:: ad_api.api.attribution.Attribution
   :noindex:
   :no-members:

.. _amazon-attribution-advertisers:

Advertisers
-----------

.. _amazon-attribution-get-advertisers:

get_advertisers
~~~~~~~~~~~~~~~

GET /attribution/advertisers -- getAdvertisersByProfile

.. automethod:: ad_api.api.attribution.Attribution.get_advertisers
   :noindex:

.. _amazon-attribution-attribution-tags:

Attribution Tags
----------------

.. _amazon-attribution-get-macro-tag:

get_macro_tag
~~~~~~~~~~~~~

GET /attribution/tags/macroTag -- getPublisherAttributionTagTemplate

.. automethod:: ad_api.api.attribution.Attribution.get_macro_tag
   :noindex:

.. _amazon-attribution-get-non-macro-template-tag:

get_non_macro_template_tag
~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /attribution/tags/nonMacroTemplateTag -- getPublisherMacroAttributionTag

.. automethod:: ad_api.api.attribution.Attribution.get_non_macro_template_tag
   :noindex:

.. _amazon-attribution-publishers:

Publishers
----------

.. _amazon-attribution-get-publishers:

get_publishers
~~~~~~~~~~~~~~

GET /attribution/publishers -- getPublishers

.. automethod:: ad_api.api.attribution.Attribution.get_publishers
   :noindex:

.. _amazon-attribution-reports:

Reports
-------

.. _amazon-attribution-post-report:

post_report
~~~~~~~~~~~

POST /attribution/report -- getAttributionTagsByCampaign

.. automethod:: ad_api.api.attribution.Attribution.post_report
   :noindex: