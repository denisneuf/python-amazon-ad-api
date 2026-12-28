LabelObjectAssociations API
===========================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-labelobjectassociations
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLLabelObjectAssociationsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLLabelObjectAssociationsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.label_object_associations.LabelObjectAssociations``

Label object associations: query.

Headers: marked AccountId only, as the contract declares ``Amazon-Ads-
AccountId`` and ``Amazon-Ads-ClientId`` as required, with no Scope.
Tested on 2026-12-28: the query answered 401 with an account carrying
profile, account and manager identifiers and with a Scope-only account,
a permissions answer and no 200 yet.

.. autoclass:: ad_api.api.v1.label_object_associations.LabelObjectAssociations
   :noindex:
   :no-members:

.. _v1-label-object-associations-query-label-object-associations:

query_label_object_associations
-------------------------------

POST /adsApi/v1/query/labelObjectAssociations -- QueryLabelObjectAssociation

.. automethod:: ad_api.api.v1.label_object_associations.LabelObjectAssociations.query_label_object_associations
   :noindex:
