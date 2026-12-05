Measurement (beta)
==================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/measurement
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Measurement_prod_3p.json

Eligibility checks, studies, their results, surveys and vendor products for the
measurement programme.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    dsp_measurement/check_audience_research_eligibility
    dsp_measurement/check_brand_lift_eligibility
    dsp_measurement/check_creative_testing_eligibility
    dsp_measurement/check_omnichannel_metrics_eligibility
    dsp_measurement/check_planning_eligibility
    dsp_measurement/list_audience_research_studies
    dsp_measurement/create_audience_research_study
    dsp_measurement/update_audience_research_study
    dsp_measurement/get_audience_research_result
    dsp_measurement/list_brand_lift_studies
    dsp_measurement/create_brand_lift_studies
    dsp_measurement/update_brand_lift_studies
    dsp_measurement/list_creative_testing_studies
    dsp_measurement/create_creative_testing_study
    dsp_measurement/update_creative_testing_study
    dsp_measurement/get_creative_testing_result
    dsp_measurement/list_omnichannel_metrics_studies
    dsp_measurement/create_omnichannel_metrics_studies
    dsp_measurement/update_omnichannel_metrics_studies
    dsp_measurement/get_omnichannel_metrics_result
    dsp_measurement/list_studies
    dsp_measurement/delete_studies
    dsp_measurement/get_brand_lift_result
    dsp_measurement/list_surveys
    dsp_measurement/create_surveys
    dsp_measurement/update_surveys
    dsp_measurement/list_vendor_products
    dsp_measurement/list_omnichannel_metrics_brands
    dsp_measurement/get_vendor_product_policies
    dsp_measurement/list_survey_question_templates


.. list-table::
    :header-rows: 1
    :widths: 10 30 30 30

    * - Method
      - Endpoint
      - Parameters
      - Python
    * - POST
      - ``/dsp/measurement/eligibility/audienceResearch``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.check_audience_research_eligibility`
    * - POST
      - ``/dsp/measurement/eligibility/brandLift``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.check_brand_lift_eligibility`
    * - POST
      - ``/dsp/measurement/eligibility/creativeTesting``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.check_creative_testing_eligibility`
    * - POST
      - ``/dsp/measurement/eligibility/omnichannelMetrics``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.check_omnichannel_metrics_eligibility`
    * - POST
      - ``/measurement/planning/eligibility``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.check_planning_eligibility`
    * - GET
      - ``/dsp/measurement/studies/audienceResearch``
      - ``maxResults``, ``nextToken``
      - :meth:`ad_api.api.dsp.DspMeasurement.list_audience_research_studies`
    * - POST
      - ``/dsp/measurement/studies/audienceResearch``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.create_audience_research_study`
    * - PUT
      - ``/dsp/measurement/studies/audienceResearch/{studyId}``
      - ``studyId`` (path), body
      - :meth:`ad_api.api.dsp.DspMeasurement.update_audience_research_study`
    * - GET
      - ``/dsp/measurement/studies/audienceResearch/{studyId}/result``
      - ``studyId`` (path)
      - :meth:`ad_api.api.dsp.DspMeasurement.get_audience_research_result`
    * - GET
      - ``/dsp/measurement/studies/brandLift``
      - ``maxResults``, ``nextToken``
      - :meth:`ad_api.api.dsp.DspMeasurement.list_brand_lift_studies`
    * - POST
      - ``/dsp/measurement/studies/brandLift``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.create_brand_lift_studies`
    * - PUT
      - ``/dsp/measurement/studies/brandLift``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.update_brand_lift_studies`
    * - GET
      - ``/dsp/measurement/studies/creativeTesting``
      - ``maxResults``, ``nextToken``
      - :meth:`ad_api.api.dsp.DspMeasurement.list_creative_testing_studies`
    * - POST
      - ``/dsp/measurement/studies/creativeTesting``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.create_creative_testing_study`
    * - PUT
      - ``/dsp/measurement/studies/creativeTesting/{studyId}``
      - ``studyId`` (path), body
      - :meth:`ad_api.api.dsp.DspMeasurement.update_creative_testing_study`
    * - GET
      - ``/dsp/measurement/studies/creativeTesting/{studyId}/result``
      - ``studyId`` (path)
      - :meth:`ad_api.api.dsp.DspMeasurement.get_creative_testing_result`
    * - GET
      - ``/dsp/measurement/studies/omnichannelMetrics``
      - ``maxResults``, ``nextToken``
      - :meth:`ad_api.api.dsp.DspMeasurement.list_omnichannel_metrics_studies`
    * - POST
      - ``/dsp/measurement/studies/omnichannelMetrics``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.create_omnichannel_metrics_studies`
    * - PUT
      - ``/dsp/measurement/studies/omnichannelMetrics``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.update_omnichannel_metrics_studies`
    * - GET
      - ``/dsp/measurement/studies/omnichannelMetrics/{studyId}/result``
      - ``studyId`` (path)
      - :meth:`ad_api.api.dsp.DspMeasurement.get_omnichannel_metrics_result`
    * - GET
      - ``/measurement/studies``
      - ``maxResults``, ``nextToken``
      - :meth:`ad_api.api.dsp.DspMeasurement.list_studies`
    * - DELETE
      - ``/measurement/studies``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.delete_studies`
    * - GET
      - ``/measurement/studies/brandLift/{studyId}/result``
      - ``studyId`` (path)
      - :meth:`ad_api.api.dsp.DspMeasurement.get_brand_lift_result`
    * - GET
      - ``/measurement/studies/surveys``
      - ``maxResults``, ``nextToken``
      - :meth:`ad_api.api.dsp.DspMeasurement.list_surveys`
    * - POST
      - ``/measurement/studies/surveys``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.create_surveys`
    * - PUT
      - ``/measurement/studies/surveys``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.update_surveys`
    * - POST
      - ``/measurement/vendorProducts/list``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.list_vendor_products`
    * - POST
      - ``/measurement/vendorProducts/omnichannelMetrics/brands/list``
      - body
      - :meth:`ad_api.api.dsp.DspMeasurement.list_omnichannel_metrics_brands`
    * - GET
      - ``/measurement/vendorProducts/policies``
      - ``maxResults``, ``nextToken``
      - :meth:`ad_api.api.dsp.DspMeasurement.get_vendor_product_policies`
    * - GET
      - ``/measurement/vendorProducts/surveyQuestionTemplates``
      - ``maxResults``, ``nextToken``
      - :meth:`ad_api.api.dsp.DspMeasurement.list_survey_question_templates`

.. autoclass:: ad_api.api.dsp.DspMeasurement
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Versions
         - Answer
       * - ``POST /dsp/measurement/eligibility/audienceResearch``
         - ``check_audience_research_eligibility``
         - 1.2
         - ``200``
       * - ``POST /dsp/measurement/eligibility/brandLift``
         - ``check_brand_lift_eligibility``
         - 1 / 1.1
         - ``200``
       * - ``POST /dsp/measurement/eligibility/creativeTesting``
         - ``check_creative_testing_eligibility``
         - 1.2
         - ``200``
       * - ``POST /dsp/measurement/eligibility/omnichannelMetrics``
         - ``check_omnichannel_metrics_eligibility``
         - 1.2 / 1.3
         - ``200``
       * - ``POST /measurement/planning/eligibility``
         - ``check_planning_eligibility``
         - 1.1 / 1.3
         - ``200``
       * - ``GET /dsp/measurement/studies/audienceResearch``
         - ``list_audience_research_studies``
         - 1.2
         - ``200``
       * - ``POST /dsp/measurement/studies/audienceResearch``
         - ``create_audience_research_study``
         - 1.2
         - ``200``
       * - ``PUT /dsp/measurement/studies/audienceResearch/{studyId}``
         - ``update_audience_research_study``
         - 1.2
         - ``200``
       * - ``GET /dsp/measurement/studies/audienceResearch/{studyId}/result``
         - ``get_audience_research_result``
         - 1.2
         - ``200``
       * - ``GET /dsp/measurement/studies/brandLift``
         - ``list_brand_lift_studies``
         - 1 – 1.3
         - ``200``
       * - ``POST /dsp/measurement/studies/brandLift``
         - ``create_brand_lift_studies``
         - 1 – 1.3
         - ``207``
       * - ``PUT /dsp/measurement/studies/brandLift``
         - ``update_brand_lift_studies``
         - 1 – 1.3
         - ``207``
       * - ``GET /dsp/measurement/studies/creativeTesting``
         - ``list_creative_testing_studies``
         - 1.2
         - ``200``
       * - ``POST /dsp/measurement/studies/creativeTesting``
         - ``create_creative_testing_study``
         - 1.2
         - ``200``
       * - ``PUT /dsp/measurement/studies/creativeTesting/{studyId}``
         - ``update_creative_testing_study``
         - 1.2
         - ``200``
       * - ``GET /dsp/measurement/studies/creativeTesting/{studyId}/result``
         - ``get_creative_testing_result``
         - 1.2
         - ``200``
       * - ``GET /dsp/measurement/studies/omnichannelMetrics``
         - ``list_omnichannel_metrics_studies``
         - 1.2 / 1.3
         - ``200``
       * - ``POST /dsp/measurement/studies/omnichannelMetrics``
         - ``create_omnichannel_metrics_studies``
         - 1.2 / 1.3
         - ``207``
       * - ``PUT /dsp/measurement/studies/omnichannelMetrics``
         - ``update_omnichannel_metrics_studies``
         - 1.2 / 1.3
         - ``207``
       * - ``GET /dsp/measurement/studies/omnichannelMetrics/{studyId}/result``
         - ``get_omnichannel_metrics_result``
         - 1.2 / 1.3
         - ``**none declared**``
       * - ``GET /measurement/studies``
         - ``list_studies``
         - 1 – 1.3
         - ``200``
       * - ``DELETE /measurement/studies``
         - ``delete_studies``
         - 1 – 1.3
         - ``207``
       * - ``GET /measurement/studies/brandLift/{studyId}/result``
         - ``get_brand_lift_result``
         - 1 / 1.1
         - ``200``
       * - ``GET /measurement/studies/surveys``
         - ``list_surveys``
         - 1 – 1.3
         - ``200``
       * - ``POST /measurement/studies/surveys``
         - ``create_surveys``
         - 1 – 1.3
         - ``207``
       * - ``PUT /measurement/studies/surveys``
         - ``update_surveys``
         - 1 – 1.3
         - ``207``
       * - ``POST /measurement/vendorProducts/list``
         - ``list_vendor_products``
         - 1 / 1.1
         - ``200``
       * - ``POST /measurement/vendorProducts/omnichannelMetrics/brands/list``
         - ``list_omnichannel_metrics_brands``
         - 1.2 / 1.3
         - ``200``
       * - ``GET /measurement/vendorProducts/policies``
         - ``get_vendor_product_policies``
         - 1 / 1.1
         - ``200``
       * - ``GET /measurement/vendorProducts/surveyQuestionTemplates``
         - ``list_survey_question_templates``
         - 1 / 1.1
         - ``200``

    ### The prefixes are not uniform

    Most routes hang from ``/dsp/measurement/``, but **planning and surveys hang
    from ``/measurement`` alone**, with no ``/dsp/``. Copy the path from the
    contract on every route; building it from a base string gets it wrong on
    these.

    ### The version is not a short number

    These media types carry ``1``, ``1.1``, ``1.2`` or ``1.3``, and several routes
    accept more than one. ``version`` goes in whole:

    .. code-block:: python

        media_type = 'application/vnd.studymanagement.v' + version + '+json'

    so ``version="1.1"`` gives ``...v1.1+json``. The default is the newest the
    route accepts, and ``brandLift`` and ``surveys`` accept all four.

    ### Two routes to watch

    ``get_omnichannel_metrics_result`` declares **no success response** at all in
    the contract. It is implemented to match the route, but there is no
    documented 200 to compare against.

    The three ``result`` routes under ``/dsp/`` declare ``Accept`` as a
    **required** header. It is the media type already sent; pass anything extra
    through ``extra_headers=``.

    ### Example

    .. code-block:: python

        from ad_api.api import DspMeasurement

        client = DspMeasurement(account='my_account', debug=False)

        res = client.list_studies(version='1.3', maxResults=20)
        lift = client.check_brand_lift_eligibility(body={...}, version='1.1')