DSP Ad Creative
===============

.. list-table::
   :header-rows: 0
   :widths: 30 70

   * - Vendor docs
     - `https://advertising.amazon.com/API/docs/en-us/dsp-ad-creative <https://advertising.amazon.com/API/docs/en-us/dsp-ad-creative>`_
   * - Specification
     - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPAdCreativeAPI-V1_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPAdCreativeAPI-V1_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.dsp.creatives.DspAdCreatives``

.. autoclass:: ad_api.api.dsp.creatives.DspAdCreatives
   :noindex:
   :no-members:

.. _dsp-ad-creative-core:

DSP Ad Creative
---------------

Tag "DSP Ad Creative" — 3 endpoints.

.. _dsp-adcreative-create:

create_ad_creative
~~~~~~~~~~~~~~~~~~

POST /dsp/v1/adCreatives -- createAdCreativeV1

.. automethod:: ad_api.api.dsp.creatives.DspAdCreatives.create_ad_creative
   :noindex:

.. _dsp-adcreative-list:

list_ad_creatives
~~~~~~~~~~~~~~~~~

POST /dsp/v1/adCreatives/list -- listAdCreativesV1

.. automethod:: ad_api.api.dsp.creatives.DspAdCreatives.list_ad_creatives
   :noindex:

.. _dsp-adcreative-update:

update_ad_creative
~~~~~~~~~~~~~~~~~~

PATCH /dsp/v1/adCreatives/{adCreativeId} -- updateAdCreativeV1

.. automethod:: ad_api.api.dsp.creatives.DspAdCreatives.update_ad_creative
   :noindex:

.. _dsp-ad-creative-moderation:

DSP Ad Creative Moderation
--------------------------

Tag "DSP Ad Creative Moderation" — 2 endpoints.

.. _dsp-adcreative-moderation-list:

list_ad_creative_moderation
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/adCreatives/moderations/list -- listAdCreativeModerationV1

.. automethod:: ad_api.api.dsp.creatives.DspAdCreatives.list_ad_creative_moderation
   :noindex:

.. _dsp-adcreative-component-moderation-list:

list_component_moderation
~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/adCreatives/componentModerations/list -- DspPostAdCreativeComponentModerationV1

.. automethod:: ad_api.api.dsp.creatives.DspAdCreatives.list_component_moderation
   :noindex:

.. _dsp-ad-creative-preview:

DSP Ad Creative Preview
-----------------------

Tag "DSP Ad Creative Preview" — 1 endpoint.

.. _dsp-adcreative-preview-method:

preview_ad_creative
~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/adCreatives/preview -- previewAdCreativeV1

.. automethod:: ad_api.api.dsp.creatives.DspAdCreatives.preview_ad_creative
   :noindex:

.. _dsp-ad-creative-validation:

DSP Ad Creative Validation
--------------------------

Tag "DSP Ad Creative Validation" — 1 endpoint.

.. _dsp-adcreative-validate:

validate_ad_creative
~~~~~~~~~~~~~~~~~~~~

GET /dsp/v1/adCreatives/{adCreativeId}/validation -- validateAdCreativeV1

.. automethod:: ad_api.api.dsp.creatives.DspAdCreatives.validate_ad_creative
   :noindex:

.. _dsp-ad-experience:

DSP Ad Experience
-----------------

Tag "DSP Ad Experience" — 2 endpoints.

.. _dsp-adexperience-update:

update_ad_experiences
~~~~~~~~~~~~~~~~~~~~~

PUT /dsp/v1/adExperiences -- updateAdExperiencesV1

.. automethod:: ad_api.api.dsp.creatives.DspAdCreatives.update_ad_experiences
   :noindex:

.. _dsp-adexperience-list:

list_ad_experiences
~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/adExperiences/list -- listAdExperiencesV1

.. automethod:: ad_api.api.dsp.creatives.DspAdCreatives.list_ad_experiences
   :noindex: