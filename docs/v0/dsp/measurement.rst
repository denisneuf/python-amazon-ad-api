.. _dsp-measurement:

.. rst-class:: hide-me

Measurement beta
================

.. rubric:: Amazon DSP measurement
   :class: fake-h1

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-measurement
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Measurement_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Measurement_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.dsp.measurement.DspMeasurement``

.. autoclass:: ad_api.api.dsp.measurement.DspMeasurement
   :noindex:
   :no-members:

.. _dsp-measurement-check-audience-research-eligibility:

check_audience_research_eligibility
-----------------------------------

POST /dsp/measurement/eligibility/audienceResearch -- CheckDSPAudienceResearchEligibility

Checks the DSP AUDIENCE_RESEARCH study type eligibility against vendor products.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.check_audience_research_eligibility
   :noindex:

.. _dsp-measurement-check-brand-lift-eligibility:

check_brand_lift_eligibility
----------------------------

POST /dsp/measurement/eligibility/brandLift -- CheckDSPBrandLiftEligibility

Checks the DSP BRAND_LIFT study type eligibility against vendor products.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.check_brand_lift_eligibility
   :noindex:

.. _dsp-measurement-check-creative-testing-eligibility:

check_creative_testing_eligibility
----------------------------------

POST /dsp/measurement/eligibility/creativeTesting -- CheckDSPCreativeTestingEligibility

Checks the DSP CREATIVE_TESTING study type eligibility against vendor products.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.check_creative_testing_eligibility
   :noindex:

.. _dsp-measurement-check-omnichannel-metrics-eligibility:

check_omnichannel_metrics_eligibility
-------------------------------------

POST /dsp/measurement/eligibility/omnichannelMetrics -- CheckDSPOmnichannelMetricsEligibility

Checks the DSP OMNICHANNEL_METRICS study type eligibility against vendor products.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.check_omnichannel_metrics_eligibility
   :noindex:

.. _dsp-measurement-list-audience-research-studies:

list_audience_research_studies
------------------------------

GET /dsp/measurement/studies/audienceResearch -- GetDSPAudienceResearchStudies

Gets one or more DSP AUDIENCE_RESEARCH studies with requested study identifiers or an advertiser identifier.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.list_audience_research_studies
   :noindex:

.. _dsp-measurement-create-audience-research-study:

create_audience_research_study
------------------------------

POST /dsp/measurement/studies/audienceResearch -- CreateDSPAudienceResearchStudy

Create new DSP AUDIENCE_RESEARCH study.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.create_audience_research_study
   :noindex:

.. _dsp-measurement-update-audience-research-study:

update_audience_research_study
------------------------------

PUT /dsp/measurement/studies/audienceResearch/{studyId} -- UpdateDSPAudienceResearchStudy

Update DSP AUDIENCE_RESEARCH study. This will be a full update.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.update_audience_research_study
   :noindex:

.. _dsp-measurement-get-audience-research-result:

get_audience_research_result
----------------------------

GET /dsp/measurement/studies/audienceResearch/{studyId}/result -- GetDSPAudienceResearchStudyResult

Gets the result of a DSP AUDIENCE_RESEARCH study.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.get_audience_research_result
   :noindex:

.. _dsp-measurement-list-brand-lift-studies:

list_brand_lift_studies
-----------------------

GET /dsp/measurement/studies/brandLift -- GetDSPBrandLiftStudies

Gets one or more DSP BRAND_LIFT studies with requested study identifiers or an advertiser identifier.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.list_brand_lift_studies
   :noindex:

.. _dsp-measurement-create-brand-lift-studies:

create_brand_lift_studies
-------------------------

POST /dsp/measurement/studies/brandLift -- CreateDSPBrandLiftStudies

Create new DSP BRAND_LIFT studies.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.create_brand_lift_studies
   :noindex:

.. _dsp-measurement-update-brand-lift-studies:

update_brand_lift_studies
-------------------------

PUT /dsp/measurement/studies/brandLift -- UpdateDSPBrandLiftStudies

Update DSP BRAND_LIFT studies. This will be a full update.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.update_brand_lift_studies
   :noindex:

.. _dsp-measurement-list-creative-testing-studies:

list_creative_testing_studies
-----------------------------

GET /dsp/measurement/studies/creativeTesting -- GetDSPCreativeTestingStudies

Gets one or more DSP CREATIVE_TESTING studies with requested study identifiers or an advertiser identifier.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.list_creative_testing_studies
   :noindex:

.. _dsp-measurement-create-creative-testing-study:

create_creative_testing_study
-----------------------------

POST /dsp/measurement/studies/creativeTesting -- CreateDSPCreativeTestingStudy

Create new DSP CREATIVE_TESTING study.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.create_creative_testing_study
   :noindex:

.. _dsp-measurement-update-creative-testing-study:

update_creative_testing_study
-----------------------------

PUT /dsp/measurement/studies/creativeTesting/{studyId} -- UpdateDSPCreativeTestingStudy

Update DSP CREATIVE_TESTING study. This will be a full update.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.update_creative_testing_study
   :noindex:

.. _dsp-measurement-get-creative-testing-result:

get_creative_testing_result
---------------------------

GET /dsp/measurement/studies/creativeTesting/{studyId}/result -- GetDSPCreativeTestingStudyResult

Gets the result of a DSP CREATIVE_TESTING study.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.get_creative_testing_result
   :noindex:

.. _dsp-measurement-list-omnichannel-metrics-studies:

list_omnichannel_metrics_studies
--------------------------------

GET /dsp/measurement/studies/omnichannelMetrics -- GetDSPOmnichannelMetricsStudies

Gets one or more DSP OMNICHANNEL_METRICS studies with requested study identifiers or an advertiser identifier.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.list_omnichannel_metrics_studies
   :noindex:

.. _dsp-measurement-create-omnichannel-metrics-studies:

create_omnichannel_metrics_studies
----------------------------------

POST /dsp/measurement/studies/omnichannelMetrics -- CreateDSPOmnichannelMetricsStudies

Create new DSP OMNICHANNEL_METRICS studies.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.create_omnichannel_metrics_studies
   :noindex:

.. _dsp-measurement-update-omnichannel-metrics-studies:

update_omnichannel_metrics_studies
----------------------------------

PUT /dsp/measurement/studies/omnichannelMetrics -- UpdateDSPOmnichannelMetricsStudies

Update DSP OMNICHANNEL_METRICS studies. This will be a full update.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.update_omnichannel_metrics_studies
   :noindex:

.. _dsp-measurement-get-omnichannel-metrics-result:

get_omnichannel_metrics_result
------------------------------

GET /dsp/measurement/studies/omnichannelMetrics/{studyId}/result -- GetDSPOmnichannelMetricsStudyResult

Gets the result of a DSP OMNICHANNEL_METRICS study.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.get_omnichannel_metrics_result
   :noindex:

.. _dsp-measurement-check-planning-eligibility:

check_planning_eligibility
--------------------------

POST /measurement/planning/eligibility -- CheckPlanningEligibility

Checks the DSP PLANNING study type eligibility against vendor products.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.check_planning_eligibility
   :noindex:

.. _dsp-measurement-delete-studies:

delete_studies
--------------

DELETE /measurement/studies -- CancelMeasurementStudies

Deletes studies.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.delete_studies
   :noindex:

.. _dsp-measurement-list-studies:

list_studies
------------

GET /measurement/studies -- GetStudies

Lists all studies across types.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.list_studies
   :noindex:

.. _dsp-measurement-get-brand-lift-result:

get_brand_lift_result
---------------------

GET /measurement/studies/brandLift/{studyId}/result -- GetDSPBrandLiftStudyResult

Gets the result of a DSP BRAND_LIFT study.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.get_brand_lift_result
   :noindex:

.. _dsp-measurement-list-surveys:

list_surveys
------------

GET /measurement/studies/surveys -- GetSurveys

Lists surveys.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.list_surveys
   :noindex:

.. _dsp-measurement-create-surveys:

create_surveys
--------------

POST /measurement/studies/surveys -- CreateSurveys

Creates surveys.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.create_surveys
   :noindex:

.. _dsp-measurement-update-surveys:

update_surveys
--------------

PUT /measurement/studies/surveys -- UpdateSurveys

Updates surveys.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.update_surveys
   :noindex:

.. _dsp-measurement-list-vendor-products:

list_vendor_products
--------------------

POST /measurement/vendorProducts/list -- vendorProduct

Lists vendor products.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.list_vendor_products
   :noindex:
.. _dsp-measurement-list-omnichannel-metrics-brands:

list_omnichannel_metrics_brands
-------------------------------

POST /measurement/vendorProducts/omnichannelMetrics/brands/list -- omnichannelMetricsBrandSearch

Lists brands available for DSP OMNICHANNEL_METRICS studies.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.list_omnichannel_metrics_brands
   :noindex:

.. _dsp-measurement-get-vendor-product-policies:

get_vendor_product_policies
---------------------------

GET /measurement/vendorProducts/policies -- vendorProductPolicy

Gets vendor product policies.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.get_vendor_product_policies
   :noindex:

.. _dsp-measurement-list-survey-question-templates:

list_survey_question_templates
------------------------------

GET /measurement/vendorProducts/surveyQuestionTemplates -- vendorProductSurveyQuestionTemplates

Lists survey question templates.

.. automethod:: ad_api.api.dsp.measurement.DspMeasurement.list_survey_question_templates
   :noindex:

