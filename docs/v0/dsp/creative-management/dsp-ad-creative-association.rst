DSP Ad Creative Association
===========================

.. list-table::
   :header-rows: 0
   :widths: 30 70

   * - Vendor docs
     - `https://advertising.amazon.com/API/docs/en-us/dsp-ad-creative-association <https://advertising.amazon.com/API/docs/en-us/dsp-ad-creative-association>`_
   * - Specification
     - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPAdCreativeAssociationAPIV1_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPAdCreativeAssociationAPIV1_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.dsp.ad_creative_association.DspAdCreativeAssociation``

.. autoclass:: ad_api.api.dsp.ad_creative_association.DspAdCreativeAssociation
   :noindex:
   :no-members:

.. _dsp-ad-creative-association-tag:

DSP Ad Creative Association
---------------------------

Esta sección agrupa los endpoints para gestionar asociaciones entre creativos y grupos de anuncios.

.. _dsp-adcreative-assoc-create:

create_associations
~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/adCreatives/associations/adGroups -- createCreativeAssociationsV1

Associates creatives with an ad group.

.. automethod:: ad_api.api.dsp.ad_creative_association.DspAdCreativeAssociation.create_associations
   :noindex:

.. _dsp-adcreative-assoc-update:

update_associations
~~~~~~~~~~~~~~~~~~~

PATCH /dsp/v1/adCreatives/associations/adGroups -- patchCreativeAssociationsV1

Updates the associations of an ad group. Same path as the create.

.. automethod:: ad_api.api.dsp.ad_creative_association.DspAdCreativeAssociation.update_associations
   :noindex:

.. _dsp-adcreative-assoc-delete:

delete_associations
~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/adCreatives/associations/adGroups/delete -- deleteCreativeAssociationsV1

Removes associations. A POST with ``/delete``: the list goes in the body.

.. automethod:: ad_api.api.dsp.ad_creative_association.DspAdCreativeAssociation.delete_associations
   :noindex:

.. _dsp-adcreative-assoc-eligible:

list_eligible_creatives
~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/adCreatives/associations/adGroups/eligibleCreatives/list -- listEligibleCreativesV1

Lists the creatives that can still be associated with an ad group. Read only.

.. automethod:: ad_api.api.dsp.ad_creative_association.DspAdCreativeAssociation.list_eligible_creatives
   :noindex:

.. _dsp-adcreative-assoc-list:

list_associations
~~~~~~~~~~~~~~~~~

POST /dsp/v1/adCreatives/associations/adGroups/list -- listCreativeAssociationsV1

Lists the creatives associated with an ad group. Read only.

.. automethod:: ad_api.api.dsp.ad_creative_association.DspAdCreativeAssociation.list_associations
   :noindex:

.. _dsp-ad-creative-association-moderation-tag:

DSP Ad Creative Association Moderation
--------------------------------------

Esta sección agrupa el endpoint para consultar el estado de moderación de las asociaciones.

.. _dsp-adcreative-assoc-moderations:

list_moderations
~~~~~~~~~~~~~~~~

POST /dsp/v1/adCreatives/associations/adGroups/moderations/list -- listCreativeAssociationModerationsV1

Lists the moderation status of the creatives on an ad group. Read only.

.. automethod:: ad_api.api.dsp.ad_creative_association.DspAdCreativeAssociation.list_moderations
   :noindex: