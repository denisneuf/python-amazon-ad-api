AdAssociations API
==================

.. list-table::
   :header-rows: 0
   :widths: 18 82

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-adassociations
   * - **Specification**
     - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLAdAssociationsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLAdAssociationsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.ad_associations.AdAssociations``

Ad association operations.

The contract requires the ``Amazon-Ads-AccountId`` and
``Amazon-Ads-ClientId`` headers. The methods carry no ``headers=``
marking: pass ``account_id`` as a method argument and it is sent as
``Amazon-Ads-AccountId``.

.. autoclass:: ad_api.api.v1.ad_associations.AdAssociations
   :noindex:
   :no-members:

.. _v1-ad-associations-create-ad-associations:

create_ad_associations
----------------------

POST /adsApi/v1/create/adAssociations -- CreateAdAssociation

.. automethod:: ad_api.api.v1.ad_associations.AdAssociations.create_ad_associations
   :noindex:

.. _v1-ad-associations-delete-ad-associations:

delete_ad_associations
----------------------

POST /adsApi/v1/delete/adAssociations -- DeleteAdAssociation

.. automethod:: ad_api.api.v1.ad_associations.AdAssociations.delete_ad_associations
   :noindex:

.. _v1-ad-associations-query-ad-associations:

query_ad_associations
---------------------

POST /adsApi/v1/query/adAssociations -- QueryAdAssociation

.. automethod:: ad_api.api.v1.ad_associations.AdAssociations.query_ad_associations
   :noindex:

.. _v1-ad-associations-update-ad-associations:

update_ad_associations
----------------------

POST /adsApi/v1/update/adAssociations -- UpdateAdAssociation

.. automethod:: ad_api.api.v1.ad_associations.AdAssociations.update_ad_associations
   :noindex:
