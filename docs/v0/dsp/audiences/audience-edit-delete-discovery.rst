.. _dsp-audience-edit-delete-discovery:

.. rst-class:: hide-me

Audience Edit, Delete, & Discovery
==================================

.. rubric:: Audience Edit, Delete, & Discovery
   :class: fake-h1

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/audiences
    * - **Specification**
      - `https://dtrnk0o2zy01c.cloudfront.net/openapi/en-us/dest/Audiences_prod_3p.json <https://dtrnk0o2zy01c.cloudfront.net/openapi/en-us/dest/Audiences_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.audiences.Audiences``

.. autoclass:: ad_api.api.audiences.Audiences
   :noindex:
   :no-members:

.. _dsp-audience-edit-delete-discovery-discovery:

Discovery
---------

.. _dsp-audience-edit-delete-discovery-list-audiences:

list_audiences
~~~~~~~~~~~~~~

POST /audiences/list -- listAudiences

Lists audiences for an advertiser.

.. automethod:: ad_api.api.audiences.Audiences.list_audiences
   :noindex:

.. _dsp-audience-edit-delete-discovery-list-audiences-taxonomy:

list_audiences_taxonomy
~~~~~~~~~~~~~~~~~~~~~~~

POST /audiences/taxonomy/list -- fetchTaxonomy

Lists audience taxonomy.

.. automethod:: ad_api.api.audiences.Audiences.list_audiences_taxonomy
   :noindex:

.. _dsp-audience-edit-delete-discovery-ads:

Ads
---

.. _dsp-audience-edit-delete-discovery-delete-audiences:

delete_audiences
~~~~~~~~~~~~~~~~

POST /dsp/audiences/delete -- DspAudienceDelete

Deletes one or more DSP targeting audiences.

.. automethod:: ad_api.api.audiences.Audiences.delete_audiences
   :noindex:

.. _dsp-audience-edit-delete-discovery-edit-audiences:

edit_audiences
~~~~~~~~~~~~~~

PUT /dsp/audiences/edit -- DspAudienceEdit

Updates existing DSP targeting audiences with full definition.

.. automethod:: ad_api.api.audiences.Audiences.edit_audiences
   :noindex:
