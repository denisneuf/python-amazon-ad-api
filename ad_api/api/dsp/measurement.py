"""Measurement (beta) /dsp/measurement and /measurement.

Contract: Measurement 3.0, the *Measurement beta* entry at the first level of
*Amazon DSP*. Twenty-eight operations over twenty-one paths: eligibility checks,
studies (audience research, brand lift, creative testing, omnichannel metrics),
their results, surveys, and the vendor products.

Two things are unusual here.

**The prefixes are not uniform.** The study routes hang from
``/dsp/measurement/studies``, but planning and surveys hang from
``/measurement`` alone. Copy the path from the contract; do not build it.

**The version is not a short number.** These media types carry ``1``, ``1.1``,
``1.2`` and ``1.3`` depending on the route, and several accept more than one.
``version`` goes in whole, so ``version=\"1.1\"`` gives
``application/vnd.studymanagement.v1.1+json``. The default is the newest the
route accepts.

Only ``Amazon-Advertising-API-ClientId`` is required as a header. ``Scope`` and
``Amazon-Ads-AccountId`` are optional. The three ``result`` routes under
``/dsp/`` also declare ``Accept`` as required, which is the media type already
sent; extra headers go through ``extra_headers=``.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspMeasurement(Client):
    r"""Measurement (beta) - /dsp/measurement and /measurement

    Documentation: https://advertising.amazon.com/API/docs/en-us/measurement
    """

    @sp_endpoint('/dsp/measurement/eligibility/audienceResearch', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def check_audience_research_eligibility(self, version: str = "1.2", **kwargs) -> ApiResponse:
        r"""
        Checks whether an advertiser can run an audience research study.
        Read only despite the POST: the query goes in the body.

        OperationId: CheckDSPAudienceResearchEligibility

        Request Body [Required]
            application/vnd.measurementeligibility.v1.2+json
            
            DSPAudienceResearchEligibilityRequestV1M2 (allOf BaseEligibilityRequestV1M2 + DSPAudienceResearchEligibilityDataV1M2):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - fundingTypeFilters
                 - array[FundingTypeV1M2]
                 - No
                 - Funding type filters. Enum: COMPLIMENTARY, CPM, FLAT_RATE. Max 100 items.
               * - vendorProductIdFilters
                 - array[string]
                 - No
                 - Vendor product ID filters. Max 100 items.
               * - vendorTypeFilters
                 - array[VendorTypeV1M2]
                 - No
                 - Vendor type filters. Enum: AMAZON, OMNICHANNEL_METRICS. Max 100 items.
               * - audienceTargetingGroup
                 - AudienceTargetingGroupV1M2
                 - **Yes**
                 - Audience targeting configuration.

            
            AudienceTargetingGroupV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - includedAudienceGroups
                 - array[AudienceGroupV1M2]
                 - No
                 - Audience groups to include. Max 100 items.
               * - excludedAudienceGroups
                 - array[AudienceGroupV1M2]
                 - No
                 - Audience groups to exclude. Max 100 items.

            
            AudienceGroupV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - audienceSegments
                 - array[AudienceSegmentV1M2]
                 - No
                 - Audience segments in this group. Max 100 items.
               * - interGroupOperator
                 - AudienceSelectionOperatorV1M2
                 - No
                 - Operator between groups. Enum: AND, OR.
               * - intraGroupOperator
                 - AudienceSelectionOperatorV1M2
                 - No
                 - Operator within group. Enum: AND, OR.

            
            AudienceSegmentV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - segmentId
                 - string
                 - **Yes**
                 - Audience segment ID from Audiences API.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementeligibility.v1.2+json
               * - Content-Type
                 - Yes
                 - application/vnd.measurementeligibility.v1.2+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - EligibilityResponseV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - metadata
                 - EligibilityMetadataV1
                 - Budget, impressions, flight length, start/end dates (read-only)
               * - nextToken
                 - string
                 - Pagination token
               * - vendorProductEligibilities
                 - array[VendorProductEligibilityV1M2]
                 - Per-vendor eligibility results

            
            VendorProductEligibilityV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - vendorProductId
                 - string
                 - Vendor product canonical identifier
               * - status
                 - EligibilityStatusV1
                 - Enum: ELIGIBLE, ELIGIBLE_WITH_WARNING, INELIGIBLE
               * - issues
                 - array[EligibilityIssueV1M2]
                 - Issues if status != ELIGIBLE

            
            EligibilityIssueV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - code
                 - string
                 - Machine-readable issue code
               * - field
                 - EligibilityFieldV1M2
                 - Enum: BUDGET, BUYER_COUNT, END_TIME, FLIGHT_LENGTH, GOAL, IMPRESSIONS, INDUSTRY, LEAD_TIME, LOCALE, ORDER, START_TIME
               * - message
                 - string
                 - Human-readable description with resolution suggestions
               * - severity
                 - EligibilityIssueSeverityV1
                 - Enum: ERROR, WARNING


        **Error Responses** (all application/vnd.measurementeligibility.v1.2+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1.2``. [optional, default: 1.2]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with eligibility check results.
        """
        media_type = 'application/vnd.measurementeligibility.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/eligibility/brandLift', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def check_brand_lift_eligibility(self, version: str = "1.1", **kwargs) -> ApiResponse:
        r"""
        Checks whether an advertiser can run a brand lift study.

        OperationId: CheckDSPBrandLiftEligibility

        Request Body [Required]
            Version 1.0: application/vnd.measurementeligibility.v1+json
            Version 1.1: application/vnd.measurementeligibility.v1.1+json
            
            DSPBrandLiftEligibilityRequestV1 / V1M1 (allOf BaseEligibilityRequestV1/V1M1 + DSPBrandLiftEligibilityDataV1):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - fundingTypeFilters
                 - array[FundingTypeV1/V1M1]
                 - No
                 - v1: COMPLIMENTARY only. v1.1: COMPLIMENTARY, THIRD_PARTY_PAYMENT. Max 100.
               * - vendorProductIdFilters
                 - array[string]
                 - No
                 - Vendor product ID filters. Max 100 items.
               * - vendorTypeFilters
                 - array[VendorTypeV1/V1M1]
                 - No
                 - v1: AMAZON only. v1.1: AMAZON, DYNATA, KANTAR, LUCID, MACROMILL, NIELSEN, UPWAVE. Max 100.
               * - orderIds
                 - array[string]
                 - **Yes**
                 - Order identifiers. Min 1, max 100.
               * - excludedLineItemIds
                 - array[string]
                 - No
                 - Line item IDs to exclude. Max 100 items.
               * - currentStudyId
                 - string
                 - No
                 - Existing study ID to add orders into.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementeligibility.v{version}+json
               * - Content-Type
                 - Yes
                 - application/vnd.measurementeligibility.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - EligibilityResponseV1 / V1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - metadata
                 - EligibilityMetadataV1
                 - Budget, impressions, flight length, start/end dates (read-only)
               * - nextToken
                 - string
                 - Pagination token
               * - vendorProductEligibilities
                 - array[VendorProductEligibilityV1/V1M2]
                 - Per-vendor eligibility results

            
            VendorProductEligibilityV1/V1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - vendorProductId
                 - string
                 - Vendor product canonical identifier
               * - status
                 - EligibilityStatusV1
                 - Enum: ELIGIBLE, ELIGIBLE_WITH_WARNING, INELIGIBLE
               * - issues
                 - array[EligibilityIssueV1/V1M2]
                 - Issues if status != ELIGIBLE

            
            EligibilityIssueV1 (v1): field enum: BUDGET, END_TIME, FLIGHT_LENGTH, GOAL, IMPRESSIONS, LEAD_TIME, LOCALE, ORDER, START_TIME
            EligibilityIssueV1M2 (v1.1+): field enum: BUDGET, BUYER_COUNT, END_TIME, FLIGHT_LENGTH, GOAL, IMPRESSIONS, INDUSTRY, LEAD_TIME, LOCALE, ORDER, START_TIME
            EligibilityIssueSeverityV1: Enum: ERROR, WARNING

        **Error Responses** (all application/vnd.measurementeligibility.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1`` or ``1.1``. [optional, default: 1.1]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with brand lift eligibility check results.
        """
        media_type = 'application/vnd.measurementeligibility.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/eligibility/creativeTesting', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def check_creative_testing_eligibility(self, version: str = "1.2", **kwargs) -> ApiResponse:
        r"""
        Checks whether an advertiser can run a creative testing study.

        OperationId: CheckDSPCreativeTestingEligibility

        Request Body [Required]
            application/vnd.measurementeligibility.v1.2+json
            
            DSPCreativeTestingEligibilityRequestV1M2 (allOf BaseEligibilityRequestV1M2 + DSPCreativeTestingEligibilityDataV1M2):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - fundingTypeFilters
                 - array[FundingTypeV1M2]
                 - No
                 - Enum: COMPLIMENTARY, CPM, FLAT_RATE. Max 100 items.
               * - vendorProductIdFilters
                 - array[string]
                 - No
                 - Vendor product ID filters. Max 100 items.
               * - vendorTypeFilters
                 - array[VendorTypeV1M2]
                 - No
                 - Enum: AMAZON, OMNICHANNEL_METRICS. Max 100 items.
               * - audienceTargetingGroup
                 - AudienceTargetingGroupV1M2
                 - **Yes**
                 - Audience targeting configuration (same as audience research).

            
            AudienceTargetingGroupV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - includedAudienceGroups
                 - array[AudienceGroupV1M2]
                 - No
                 - Audience groups to include. Max 100 items.
               * - excludedAudienceGroups
                 - array[AudienceGroupV1M2]
                 - No
                 - Audience groups to exclude. Max 100 items.

            
            AudienceGroupV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - audienceSegments
                 - array[AudienceSegmentV1M2]
                 - No
                 - Audience segments in this group. Max 100 items.
               * - interGroupOperator
                 - AudienceSelectionOperatorV1M2
                 - No
                 - Operator between groups. Enum: AND, OR.
               * - intraGroupOperator
                 - AudienceSelectionOperatorV1M2
                 - No
                 - Operator within group. Enum: AND, OR.

            
            AudienceSegmentV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - segmentId
                 - string
                 - **Yes**
                 - Audience segment ID from Audiences API.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementeligibility.v1.2+json
               * - Content-Type
                 - Yes
                 - application/vnd.measurementeligibility.v1.2+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - EligibilityResponseV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - metadata
                 - EligibilityMetadataV1
                 - Budget, impressions, flight length, start/end dates (read-only)
               * - nextToken
                 - string
                 - Pagination token
               * - vendorProductEligibilities
                 - array[VendorProductEligibilityV1M2]
                 - Per-vendor eligibility results

            
            VendorProductEligibilityV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - vendorProductId
                 - string
                 - Vendor product canonical identifier
               * - status
                 - EligibilityStatusV1
                 - Enum: ELIGIBLE, ELIGIBLE_WITH_WARNING, INELIGIBLE
               * - issues
                 - array[EligibilityIssueV1M2]
                 - Issues if status != ELIGIBLE

            
            EligibilityIssueV1M2: field enum includes BUYER_COUNT, INDUSTRY (vs v1)
            EligibilityIssueSeverityV1: Enum: ERROR, WARNING

        **Error Responses** (all application/vnd.measurementeligibility.v1.2+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1.2``. [optional, default: 1.2]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with creative testing eligibility check results.
        """
        media_type = 'application/vnd.measurementeligibility.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/eligibility/omnichannelMetrics', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def check_omnichannel_metrics_eligibility(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Checks whether an advertiser can use omnichannel metrics.

        OperationId: CheckDSPOmnichannelMetricsEligibility

        Request Body [Required]
            Version 1.2: application/vnd.measurementeligibility.v1.2+json
            Version 1.3: application/vnd.measurementeligibility.v1.3+json
            
            DSPOmnichannelMetricsEligibilityRequestV1M2 / V1M3 (allOf BaseEligibilityRequestV1M2/V1M3 + DSPOmnichannelMetricsEligibilityDataV1M2):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - fundingTypeFilters
                 - array[FundingTypeV1M2/V1M3]
                 - No
                 - v1.2: COMPLIMENTARY, CPM, FLAT_RATE. v1.3: COMPLIMENTARY, CPM, THIRD_PARTY_PAYMENT. Max 100.
               * - vendorProductIdFilters
                 - array[string]
                 - No
                 - Vendor product ID filters. Max 100 items.
               * - vendorTypeFilters
                 - array[VendorTypeV1M2/V1M3]
                 - No
                 - v1.2: AMAZON, OMNICHANNEL_METRICS. v1.3: AMAZON, DYNATA, KANTAR, LUCID, MACROMILL, NIELSEN, OMNICHANNEL_METRICS, UPWAVE. Max 100.
               * - brandIds
                 - array[string]
                 - No
                 - Canonical brand IDs for omnichannel tracking. Max 100 items.
               * - orderIds
                 - array[string]
                 - No
                 - Order identifiers. Max 100 items.
               * - excludedLineItemIds
                 - array[string]
                 - No
                 - Line item IDs to exclude. Max 100 items.
               * - currentStudyId
                 - string
                 - No
                 - Existing study ID to add orders into.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementeligibility.v{version}+json
               * - Content-Type
                 - Yes
                 - application/vnd.measurementeligibility.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - EligibilityResponseV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - metadata
                 - EligibilityMetadataV1
                 - Budget, impressions, flight length, start/end dates (read-only)
               * - nextToken
                 - string
                 - Pagination token
               * - vendorProductEligibilities
                 - array[VendorProductEligibilityV1M2]
                 - Per-vendor eligibility results

            
            VendorProductEligibilityV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - vendorProductId
                 - string
                 - Vendor product canonical identifier
               * - status
                 - EligibilityStatusV1
                 - Enum: ELIGIBLE, ELIGIBLE_WITH_WARNING, INELIGIBLE
               * - issues
                 - array[EligibilityIssueV1M2]
                 - Issues if status != ELIGIBLE

            
            EligibilityIssueV1M2: field enum: BUDGET, BUYER_COUNT, END_TIME, FLIGHT_LENGTH, GOAL, IMPRESSIONS, INDUSTRY, LEAD_TIME, LOCALE, ORDER, START_TIME
            EligibilityIssueSeverityV1: Enum: ERROR, WARNING

        **Error Responses** (all application/vnd.measurementeligibility.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1.2`` or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with omnichannel metrics eligibility check results.
        """
        media_type = 'application/vnd.measurementeligibility.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/measurement/planning/eligibility', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def check_planning_eligibility(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Checks eligibility for measurement planning. Note the path: /measurement/planning,
        not /dsp/measurement/planning like the rest.

        OperationId: CheckPlanningEligibility

        Request Body [Required]
            Version 1.1: application/vnd.measurementeligibility.v1.1+json
            Version 1.3: application/vnd.measurementeligibility.v1.3+json
            
            PlanningEligibilityRequestV1M3 (allOf BaseEligibilityRequestV1M2 + PlanningEligibilityDataV1M3):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - fundingTypeFilters
                 - array[FundingTypeV1M3]
                 - No
                 - Enum: COMPLIMENTARY, CPM, THIRD_PARTY_PAYMENT. Max 100 items.
               * - vendorProductIdFilters
                 - array[string]
                 - No
                 - Vendor product ID filters. Max 100 items.
               * - vendorTypeFilters
                 - array[VendorTypeV1M3]
                 - No
                 - Enum: AMAZON, DYNATA, KANTAR, LUCID, MACROMILL, NIELSEN, OMNICHANNEL_METRICS, UPWAVE. Max 100.
               * - advertiserId
                 - string
                 - **Yes**
                 - Advertiser identifier.
               * - locale
                 - MeasurementLocaleV1
                 - **Yes**
                 - Enum: DE_DE, EN_CA, EN_GB, EN_US, ES_ES, ES_MX, FR_FR, IT_IT, PT_BR.
               * - orderMetadata
                 - array[PlanningOrderMetadataV1M3]
                 - **Yes**
                 - Order metadata for planning.
               * - studyTypeFilters
                 - array[StudyTypeV1M2]
                 - No
                 - Enum: AUDIENCE_RESEARCH, BRAND_LIFT, CREATIVE_TESTING, OMNICHANNEL_METRICS. Min 1, max 100.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementeligibility.v{version}+json
               * - Content-Type
                 - Yes
                 - application/vnd.measurementeligibility.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - PlanningEligibilityResponseV1M3:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - planningEligibilities
                 - array[PlanningEligibilityV1M3]
                 - Per-study-type eligibility results

            
            PlanningEligibilityV1M3:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - studyType
                 - StudyTypeV1M2
                 - Enum: AUDIENCE_RESEARCH, BRAND_LIFT, CREATIVE_TESTING, OMNICHANNEL_METRICS
               * - status
                 - EligibilityStatusV1
                 - Enum: ELIGIBLE, ELIGIBLE_WITH_WARNING, INELIGIBLE
               * - issues
                 - array[EligibilityIssueV1M2]
                 - Issues if status != ELIGIBLE
               * - vendorProductEligibilities
                 - array[VendorProductEligibilityV1M2]
                 - Per-vendor details


        **Error Responses** (all application/vnd.measurementeligibility.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1.1`` or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with planning eligibility check results.
        """
        media_type = 'application/vnd.measurementeligibility.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/audienceResearch', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_audience_research_studies(self, version: str = "1.2", **kwargs) -> ApiResponse:
        r"""
        Lists audience research studies. Read only.

        OperationId: GetDSPAudienceResearchStudies

        Query Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyIds
                 - array[string]
                 - No
                 - Study IDs to filter. Max 100.
               * - advertiserId
                 - string
                 - No
                 - Advertiser ID filter.
               * - maxResults
                 - integer
                 - No
                 - Max results per page.
               * - nextToken
                 - string
                 - No
                 - Pagination token.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v1.2+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - PaginatedDSPAudienceResearchStudiesV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - measurements
                 - array[DSPAudienceResearchStudyV1M2]
                 - Array of audience research studies
               * - nextToken
                 - string
                 - Pagination token for next page

            
            DSPAudienceResearchStudyV1M2 (allOf BaseStudyV1M2 + DSPCampaignPlanningMetadataV1M2 + DSPAudienceResearchMetadataV1M2):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Study canonical identifier (immutable, required for update)
               * - name
                 - string
                 - Study name
               * - status
                 - StudyStatusV1
                 - Enum: APPROVED, CANCELLED, DRAFT, ENDED, INFEASIBLE, PENDING, REJECTED, RUNNING
               * - submissionType
                 - StudySubmissionTypeV1
                 - Enum: DRAFT, SUBMISSION (write-only)
               * - advertiserId
                 - string
                 - Associated advertiser (immutable)
               * - audienceTargetingGroup
                 - AudienceTargetingGroupV1M2
                 - Audience targeting config
               * - brandName
                 - string
                 - Study brand name
               * - peerNames
                 - array[string]
                 - Peer names for brand. Max 100.
               * - productCategory
                 - string
                 - Product category
               * - surveyId
                 - string
                 - Associated survey ID
               * - vendorProductId
                 - string
                 - Vendor product ID
               * - createDate
                 - string (date-time)
                 - Creation date UTC (read-only)
               * - lastUpdatedDate
                 - string (date-time)
                 - Last update UTC (read-only)
               * - startDate
                 - string (date-time)
                 - Start date UTC (read-only)
               * - endDate
                 - string (date-time)
                 - End date UTC (read-only)
               * - reviewDate
                 - string (date-time)
                 - Review date UTC (read-only)
               * - comment
                 - string
                 - Approver comment (read-only)
               * - statusReasons
                 - array[string]
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - Enum: AVAILABLE (read-only)
               * - externalReferenceId
                 - string
                 - Vendor reference for EXTERNAL_BILLING (optional)


        **Error Responses** (application/vnd.studymanagement.v1.2+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1.2``. [optional, default: 1.2]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with paginated audience research studies.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/audienceResearch', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_audience_research_study(self, version: str = "1.2", **kwargs) -> ApiResponse:
        r"""
        Creates an audience research study.

        OperationId: CreateDSPAudienceResearchStudy

        Request Body [Required]
            application/vnd.studymanagement.v1.2+json
            
            CreateDSPAudienceResearchStudyV1M2 (allOf BaseStudyV1M2 + DSPCampaignPlanningMetadataV1M2 + DSPAudienceResearchMetadataV1M2):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - name
                 - string
                 - **Yes**
                 - Study name
               * - advertiserId
                 - string
                 - **Yes**
                 - Advertiser identifier (immutable)
               * - surveyId
                 - string
                 - **Yes**
                 - Survey canonical identifier
               * - vendorProductId
                 - string
                 - **Yes**
                 - Vendor product canonical identifier
               * - startDate
                 - string (date-time)
                 - **Yes**
                 - Study start date UTC (ISO 8601)
               * - endDate
                 - string (date-time)
                 - **Yes**
                 - Study end date UTC (ISO 8601)
               * - audienceTargetingGroup
                 - AudienceTargetingGroupV1M2
                 - **Yes**
                 - Audience targeting configuration
               * - brandName
                 - string
                 - **Yes**
                 - Study brand name
               * - productCategory
                 - string
                 - **Yes**
                 - Product category
               * - peerNames
                 - array[string]
                 - No
                 - Peer names for brand. Max 100.
               * - submissionType
                 - StudySubmissionTypeV1
                 - No
                 - Enum: DRAFT, SUBMISSION. Default: SUBMISSION. Write-only.
               * - externalReferenceId
                 - string
                 - No
                 - Vendor reference for EXTERNAL_BILLING studies
               * - status
                 - StudyStatusV1
                 - No
                 - Only required if DRAFT. Enum: APPROVED, CANCELLED, DRAFT, ENDED, INFEASIBLE, PENDING, REJECTED, RUNNING
               * - statusReasons
                 - array[string]
                 - No
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - No
                 - Enum: AVAILABLE (read-only)


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v1.2+json
               * - Content-Type
                 - Yes
                 - application/vnd.studymanagement.v1.2+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - DSPAudienceResearchStudyV1M2 (same schema as list response item):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Created study canonical identifier
               * - name
                 - string
                 - Study name
               * - status
                 - StudyStatusV1
                 - Study status
               * - ...
                 - ...
                 - All other fields as in list response


        **Error Responses** (application/vnd.studymanagement.v1.2+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Bad request
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests


        Keyword Args
            - ``version`` (str): Media type version, ``1.2``. [optional, default: 1.2]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with created audience research study.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/audienceResearch/{}', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_audience_research_study(self, studyId, version: str = "1.2", **kwargs) -> ApiResponse:
        r"""
        Updates an audience research study.

        OperationId: UpdateDSPAudienceResearchStudy

        Path Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyId
                 - string
                 - **Yes**
                 - Study canonical identifier


        Request Body [Required]
            application/vnd.studymanagement.v1.2+json
            
            UpdateDSPAudienceResearchStudyV1M2 (extends CreateDSPAudienceResearchStudyV1M2, id is required):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - id
                 - string
                 - **Yes**
                 - Study canonical identifier (must match path studyId)
               * - name
                 - string
                 - **Yes**
                 - Study name
               * - advertiserId
                 - string
                 - **Yes**
                 - Advertiser identifier (immutable)
               * - surveyId
                 - string
                 - **Yes**
                 - Survey canonical identifier
               * - vendorProductId
                 - string
                 - **Yes**
                 - Vendor product canonical identifier
               * - startDate
                 - string (date-time)
                 - **Yes**
                 - Study start date UTC
               * - endDate
                 - string (date-time)
                 - **Yes**
                 - Study end date UTC
               * - audienceTargetingGroup
                 - AudienceTargetingGroupV1M2
                 - **Yes**
                 - Audience targeting configuration
               * - brandName
                 - string
                 - **Yes**
                 - Study brand name
               * - productCategory
                 - string
                 - **Yes**
                 - Product category
               * - peerNames
                 - array[string]
                 - No
                 - Peer names for brand. Max 100.
               * - submissionType
                 - StudySubmissionTypeV1
                 - No
                 - Enum: DRAFT, SUBMISSION. Default: SUBMISSION. Write-only.
               * - externalReferenceId
                 - string
                 - No
                 - Vendor reference for EXTERNAL_BILLING
               * - status
                 - StudyStatusV1
                 - No
                 - Only required if DRAFT
               * - statusReasons
                 - array[string]
                 - No
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - No
                 - Enum: AVAILABLE (read-only)


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v1.2+json
               * - Content-Type
                 - Yes
                 - application/vnd.studymanagement.v1.2+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - DSPAudienceResearchStudyV1M2 (updated study):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Study canonical identifier
               * - ...
                 - ...
                 - All fields as in create response


        **Error Responses** (application/vnd.studymanagement.v1.2+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Bad request
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests


        Keyword Args
            - ``studyId`` (str): Study canonical identifier. [required, path]
            - ``version`` (str): Media type version, ``1.2``. [optional, default: 1.2]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with updated audience research study.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), studyId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/audienceResearch/{}/result', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_audience_research_result(self, studyId, version: str = "1.2", **kwargs) -> ApiResponse:
        r"""
        Reads the result of an audience research study.

        OperationId: GetDSPAudienceResearchStudyResult

        The contract declares ``Accept`` as a **required** header on this route, which is
        the media type already sent. Pass more headers through ``extra_headers=``.

        Path Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyId
                 - string
                 - **Yes**
                 - Study canonical identifier


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementresult.v1.2+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID
               * - (extra_headers)
                 - No
                 - Additional headers passed via extra_headers=


        Returns
            ApiResponse
            
            **200** Success - AudienceResearchStudyResultV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - studyId
                 - string
                 - Study canonical identifier
               * - totalResponses
                 - number
                 - Total survey responses received
               * - surveyResponses
                 - array[SurveyResponseResultV1]
                 - Detailed response rates by segment

            
            SurveyResponseResultV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - questionId
                 - string
                 - Survey question identifier
               * - responseId
                 - string
                 - Response option identifier
               * - segment
                 - string
                 - Audience segment
               * - count
                 - integer
                 - Number of responses
               * - rate
                 - number
                 - Response rate (0-1)


        **Error Responses** (application/vnd.measurementresult.v1.2+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``studyId`` (str): Study canonical identifier. [required, path]
            - ``version`` (str): Media type version, ``1.2``. [optional, default: 1.2]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers (contract requires Accept). [optional]

        Returns
            ApiResponse with audience research study results.
        """
        media_type = 'application/vnd.measurementresult.v' + version + '+json'
        headers = {'Accept': media_type}
        headers.update(kwargs.pop('extra_headers', {}))
        return self._request(fill_query_params(kwargs.pop('path'), studyId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/brandLift', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_brand_lift_studies(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Lists brand lift studies. Read only. Supports four versions: 1, 1.1, 1.2, 1.3.

        OperationId: GetDSPBrandLiftStudies

        Query Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyIdFilters
                 - array[string]
                 - No
                 - Study IDs to filter. Max 100.
               * - advertiserId
                 - string
                 - No
                 - Advertiser ID filter.
               * - maxResults
                 - integer
                 - No
                 - Max results per page.
               * - nextToken
                 - string
                 - No
                 - Pagination token.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - PaginatedDSPBrandLiftStudiesV1 / V1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - measurements
                 - array[DSPBrandLiftStudyV1 / V1M1]
                 - Array of brand lift studies
               * - nextToken
                 - string
                 - Pagination token

            
            DSPBrandLiftStudyV1 (allOf BaseStudyV1 + DSPCampaignMeasurementMetadataV1 + DSPBrandLiftMetadataV1):
            DSPBrandLiftStudyV1M1 (allOf BaseStudyV1M1 + DSPCampaignMeasurementMetadataV1M1 + DSPBrandLiftMetadataV1M1):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Study canonical identifier (immutable, required for update)
               * - name
                 - string
                 - Study name
               * - status
                 - StudyStatusV1
                 - Enum: APPROVED, CANCELLED, DRAFT, ENDED, INFEASIBLE, PENDING, REJECTED, RUNNING
               * - submissionType
                 - StudySubmissionTypeV1
                 - Enum: DRAFT, SUBMISSION (write-only)
               * - advertiserId
                 - string
                 - Associated advertiser (immutable)
               * - orderIds
                 - array[string]
                 - Order IDs. Min 1, max 100.
               * - excludedLineItemIds
                 - array[string]
                 - Excluded line items. Max 100.
               * - benchmarkCategory
                 - BenchmarkCategoryV1
                 - Enum: 30+ categories (APPLIANCES, AUTOMOTIVE, BEAUTY, etc.)
               * - brandName
                 - string
                 - Study brand name
               * - peerNames
                 - array[string]
                 - Peer names. Max 100.
               * - productCategory
                 - string
                 - Product category
               * - verb
                 - string
                 - v1.1+ only: Verb for survey questions
               * - surveyId
                 - string
                 - Associated survey ID
               * - vendorProductId
                 - string
                 - Vendor product ID
               * - createDate
                 - string (date-time)
                 - Creation UTC (read-only)
               * - lastUpdatedDate
                 - string (date-time)
                 - Last update UTC (read-only)
               * - startDate
                 - string (date-time)
                 - Start date UTC (read-only)
               * - endDate
                 - string (date-time)
                 - End date UTC (read-only)
               * - reviewDate
                 - string (date-time)
                 - Review date UTC (read-only)
               * - comment
                 - string
                 - Approver comment (read-only)
               * - statusReasons
                 - array[string]
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - Enum: AVAILABLE (read-only)
               * - externalReferenceId
                 - string
                 - Vendor reference (optional)
               * - links
                 - array[ResourceLinkV1M1]
                 - v1.1+ only: Resource links (read-only)
               * - rejectionReasons
                 - array[string]
                 - Deprecated, use statusReasons


        **Error Responses** (application/vnd.studymanagement.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1``, ``1.1``, ``1.2``, or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with paginated brand lift studies.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/brandLift', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_brand_lift_studies(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Creates brand lift studies. The body carries a list (max 1), hence the 207 multi-status.

        OperationId: CreateDSPBrandLiftStudies

        Request Body [Required]
            Version 1.0: application/vnd.studymanagement.v1+json
            Version 1.1: application/vnd.studymanagement.v1.1+json
            Version 1.2: application/vnd.studymanagement.v1.2+json
            Version 1.3: application/vnd.studymanagement.v1.3+json
            
            Array of DSPBrandLiftStudyV1 / V1M1 (minItems: 1, maxItems: 1):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - name
                 - string
                 - **Yes**
                 - Study name
               * - advertiserId
                 - string
                 - **Yes**
                 - Advertiser identifier (immutable)
               * - surveyId
                 - string
                 - **Yes**
                 - Survey canonical identifier
               * - vendorProductId
                 - string
                 - **Yes**
                 - Vendor product canonical identifier
               * - startDate
                 - string (date-time)
                 - **Yes**
                 - Study start date UTC
               * - endDate
                 - string (date-time)
                 - **Yes**
                 - Study end date UTC
               * - orderIds
                 - array[string]
                 - **Yes**
                 - Order IDs. Min 1, max 100.
               * - excludedLineItemIds
                 - array[string]
                 - No
                 - Excluded line items. Max 100.
               * - benchmarkCategory
                 - BenchmarkCategoryV1
                 - **Yes**
                 - Enum: 30+ categories (APPLIANCES, AUTOMOTIVE, BEAUTY, etc.)
               * - brandName
                 - string
                 - **Yes**
                 - Study brand name
               * - peerNames
                 - array[string]
                 - No
                 - Peer names. Max 100.
               * - productCategory
                 - string
                 - **Yes**
                 - Product category
               * - verb
                 - string
                 - v1.1+ only
                 - Verb for survey questions
               * - submissionType
                 - StudySubmissionTypeV1
                 - No
                 - Enum: DRAFT, SUBMISSION. Default: SUBMISSION. Write-only.
               * - externalReferenceId
                 - string
                 - No
                 - Vendor reference for EXTERNAL_BILLING
               * - status
                 - StudyStatusV1
                 - No
                 - Only required if DRAFT
               * - statusReasons
                 - array[string]
                 - No
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - No
                 - Enum: AVAILABLE (read-only)


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Content-Type
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **207** Multi-Status - StudyResponsesV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - requestId
                 - string
                 - Unique request identifier
               * - responses
                 - array[StudyResponseV1]
                 - Per-study results

            
            StudyResponseV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - studyId
                 - string
                 - Created study ID
               * - status
                 - string
                 - HTTP status code for this study
               * - errors
                 - array[ErrorV1]
                 - Errors if any


        **Error Responses** (application/vnd.studymanagement.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 422
                 - ErrorV1
                 - Validation error
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1``, ``1.1``, ``1.2``, or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above (array with 1 study object). [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with 207 multi-status for brand lift study creation.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/brandLift', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_brand_lift_studies(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Updates brand lift studies in bulk. No path parameter: the ids go in the body.

        OperationId: UpdateDSPBrandLiftStudies

        Request Body [Required]
            Version 1.0: application/vnd.studymanagement.v1+json
            Version 1.1: application/vnd.studymanagement.v1.1+json
            Version 1.2: application/vnd.studymanagement.v1.2+json
            Version 1.3: application/vnd.studymanagement.v1.3+json
            
            Array of DSPBrandLiftStudyV1 / V1M1 (each requires `id` field):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - id
                 - string
                 - **Yes**
                 - Study canonical identifier
               * - name
                 - string
                 - **Yes**
                 - Study name
               * - advertiserId
                 - string
                 - **Yes**
                 - Advertiser identifier (immutable)
               * - surveyId
                 - string
                 - **Yes**
                 - Survey canonical identifier
               * - vendorProductId
                 - string
                 - **Yes**
                 - Vendor product canonical identifier
               * - startDate
                 - string (date-time)
                 - **Yes**
                 - Study start date UTC
               * - endDate
                 - string (date-time)
                 - **Yes**
                 - Study end date UTC
               * - orderIds
                 - array[string]
                 - **Yes**
                 - Order IDs. Min 1, max 100.
               * - excludedLineItemIds
                 - array[string]
                 - No
                 - Excluded line items. Max 100.
               * - benchmarkCategory
                 - BenchmarkCategoryV1
                 - **Yes**
                 - Enum: 30+ categories
               * - brandName
                 - string
                 - **Yes**
                 - Study brand name
               * - peerNames
                 - array[string]
                 - No
                 - Peer names. Max 100.
               * - productCategory
                 - string
                 - **Yes**
                 - Product category
               * - verb
                 - string
                 - v1.1+ only
                 - Verb for survey questions
               * - submissionType
                 - StudySubmissionTypeV1
                 - No
                 - Enum: DRAFT, SUBMISSION. Default: SUBMISSION. Write-only.
               * - externalReferenceId
                 - string
                 - No
                 - Vendor reference for EXTERNAL_BILLING
               * - status
                 - StudyStatusV1
                 - No
                 - Only required if DRAFT
               * - statusReasons
                 - array[string]
                 - No
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - No
                 - Enum: AVAILABLE (read-only)


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Content-Type
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **207** Multi-Status - StudyResponsesV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - requestId
                 - string
                 - Unique request identifier
               * - responses
                 - array[StudyResponseV1]
                 - Per-study update results

            
            StudyResponseV1: studyId, status, errors[]

        **Error Responses** (application/vnd.studymanagement.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 422
                 - ErrorV1
                 - Validation error
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1``, ``1.1``, ``1.2``, or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above (array of study objects with id). [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with 207 multi-status for brand lift study updates.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/creativeTesting', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_creative_testing_studies(self, version: str = "1.2", **kwargs) -> ApiResponse:
        r"""
        Lists creative testing studies. Read only.

        OperationId: GetDSPCreativeTestingStudies

        Query Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyIds
                 - array[string]
                 - No
                 - Study IDs to filter. Max 100.
               * - advertiserId
                 - string
                 - No
                 - Advertiser ID filter.
               * - maxResults
                 - integer
                 - No
                 - Max results per page.
               * - nextToken
                 - string
                 - No
                 - Pagination token.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v1.2+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - PaginatedDSPCreativeTestingStudiesV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - measurements
                 - array[DSPCreativeTestingStudyV1M2]
                 - Array of creative testing studies
               * - nextToken
                 - string
                 - Pagination token for next page

            
            DSPCreativeTestingStudyV1M2 (allOf BaseStudyV1M2 + DSPCampaignPlanningMetadataV1M2 + DSPCreativeTestingMetadataV1M2):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Study canonical identifier (immutable, required for update)
               * - name
                 - string
                 - Study name
               * - status
                 - StudyStatusV1
                 - Enum: APPROVED, CANCELLED, DRAFT, ENDED, INFEASIBLE, PENDING, REJECTED, RUNNING
               * - submissionType
                 - StudySubmissionTypeV1
                 - Enum: DRAFT, SUBMISSION (write-only)
               * - advertiserId
                 - string
                 - Associated advertiser (immutable)
               * - assets
                 - array[AssetV1M2]
                 - Creative assets for testing. Min 1, max 10.
               * - audienceTargetingGroup
                 - AudienceTargetingGroupV1M2
                 - Audience targeting configuration
               * - brandName
                 - string
                 - Study brand name
               * - productCategory
                 - string
                 - Optional product category
               * - surveyId
                 - string
                 - Associated survey ID
               * - vendorProductId
                 - string
                 - Vendor product ID
               * - createDate
                 - string (date-time)
                 - Creation date UTC (read-only)
               * - lastUpdatedDate
                 - string (date-time)
                 - Last update UTC (read-only)
               * - startDate
                 - string (date-time)
                 - Start date UTC (read-only)
               * - endDate
                 - string (date-time)
                 - End date UTC (read-only)
               * - reviewDate
                 - string (date-time)
                 - Review date UTC (read-only)
               * - comment
                 - string
                 - Approver comment (read-only)
               * - statusReasons
                 - array[string]
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - Enum: AVAILABLE (read-only)
               * - externalReferenceId
                 - string
                 - Vendor reference for EXTERNAL_BILLING (optional)


        **Error Responses** (application/vnd.studymanagement.v1.2+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1.2``. [optional, default: 1.2]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with paginated creative testing studies.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/creativeTesting', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_creative_testing_study(self, version: str = "1.2", **kwargs) -> ApiResponse:
        r"""
        Creates a creative testing study.

        OperationId: CreateDSPCreativeTestingStudy

        Request Body [Required]
            application/vnd.studymanagement.v1.2+json
            
            CreateDSPCreativeTestingStudyV1M2 (allOf BaseStudyV1M2 + DSPCampaignPlanningMetadataV1M2 + DSPCreativeTestingMetadataV1M2):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - name
                 - string
                 - **Yes**
                 - Study name
               * - advertiserId
                 - string
                 - **Yes**
                 - Advertiser identifier (immutable)
               * - surveyId
                 - string
                 - **Yes**
                 - Survey canonical identifier
               * - vendorProductId
                 - string
                 - **Yes**
                 - Vendor product canonical identifier
               * - startDate
                 - string (date-time)
                 - **Yes**
                 - Study start date UTC (ISO 8601)
               * - endDate
                 - string (date-time)
                 - **Yes**
                 - Study end date UTC (ISO 8601)
               * - assets
                 - array[AssetV1M2]
                 - **Yes**
                 - Creative assets for testing. Min 1, max 10.
               * - audienceTargetingGroup
                 - AudienceTargetingGroupV1M2
                 - **Yes**
                 - Audience targeting configuration
               * - brandName
                 - string
                 - **Yes**
                 - Study brand name
               * - productCategory
                 - string
                 - No
                 - Optional study product category
               * - submissionType
                 - StudySubmissionTypeV1
                 - No
                 - Enum: DRAFT, SUBMISSION. Default: SUBMISSION. Write-only.
               * - externalReferenceId
                 - string
                 - No
                 - Vendor reference for EXTERNAL_BILLING studies
               * - status
                 - StudyStatusV1
                 - No
                 - Only required if DRAFT. Enum: APPROVED, CANCELLED, DRAFT, ENDED, INFEASIBLE, PENDING, REJECTED, RUNNING
               * - statusReasons
                 - array[string]
                 - No
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - No
                 - Enum: AVAILABLE (read-only)

            
            AssetV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - assetId
                 - string
                 - **Yes**
                 - Asset identifier from Creative Asset Library
               * - assetType
                 - AssetTypeV1M2
                 - **Yes**
                 - Enum: IMAGE, VIDEO
               * - version
                 - string
                 - **Yes**
                 - Asset version


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v1.2+json
               * - Content-Type
                 - Yes
                 - application/vnd.studymanagement.v1.2+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - DSPCreativeTestingStudyV1M2 (same schema as list response item):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Created study canonical identifier
               * - name
                 - string
                 - Study name
               * - status
                 - StudyStatusV1
                 - Study status
               * - ...
                 - ...
                 - All other fields as in list response


        **Error Responses** (application/vnd.studymanagement.v1.2+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Bad request
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests


        Keyword Args
            - ``version`` (str): Media type version, ``1.2``. [optional, default: 1.2]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with created creative testing study.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/creativeTesting/{}', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_creative_testing_study(self, studyId, version: str = "1.2", **kwargs) -> ApiResponse:
        r"""
        Updates a creative testing study.

        OperationId: UpdateDSPCreativeTestingStudy

        Path Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyId
                 - string
                 - **Yes**
                 - Study canonical identifier


        Request Body [Required]
            application/vnd.studymanagement.v1.2+json
            
            UpdateDSPCreativeTestingStudyV1M2 (extends CreateDSPCreativeTestingStudyV1M2, id is required):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - id
                 - string
                 - **Yes**
                 - Study canonical identifier (must match path studyId)
               * - name
                 - string
                 - **Yes**
                 - Study name
               * - advertiserId
                 - string
                 - **Yes**
                 - Advertiser identifier (immutable)
               * - surveyId
                 - string
                 - **Yes**
                 - Survey canonical identifier
               * - vendorProductId
                 - string
                 - **Yes**
                 - Vendor product canonical identifier
               * - startDate
                 - string (date-time)
                 - **Yes**
                 - Study start date UTC
               * - endDate
                 - string (date-time)
                 - **Yes**
                 - Study end date UTC
               * - assets
                 - array[AssetV1M2]
                 - **Yes**
                 - Creative assets for testing. Min 1, max 10.
               * - audienceTargetingGroup
                 - AudienceTargetingGroupV1M2
                 - **Yes**
                 - Audience targeting configuration
               * - brandName
                 - string
                 - **Yes**
                 - Study brand name
               * - productCategory
                 - string
                 - No
                 - Optional study product category
               * - submissionType
                 - StudySubmissionTypeV1
                 - No
                 - Enum: DRAFT, SUBMISSION. Default: SUBMISSION. Write-only.
               * - externalReferenceId
                 - string
                 - No
                 - Vendor reference for EXTERNAL_BILLING
               * - status
                 - StudyStatusV1
                 - No
                 - Only required if DRAFT
               * - statusReasons
                 - array[string]
                 - No
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - No
                 - Enum: AVAILABLE (read-only)


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v1.2+json
               * - Content-Type
                 - Yes
                 - application/vnd.studymanagement.v1.2+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - DSPCreativeTestingStudyV1M2 (updated study):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Study canonical identifier
               * - ...
                 - ...
                 - All fields as in create response


        **Error Responses** (application/vnd.studymanagement.v1.2+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Bad request
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests


        Keyword Args
            - ``studyId`` (str): Study canonical identifier. [required, path]
            - ``version`` (str): Media type version, ``1.2``. [optional, default: 1.2]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with updated creative testing study.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), studyId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/creativeTesting/{}/result', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_creative_testing_result(self, studyId, version: str = "1.2", **kwargs) -> ApiResponse:
        r"""
        Reads the result of a creative testing study.

        OperationId: GetDSPCreativeTestingStudyResult

        The contract declares ``Accept`` as a **required** header on this route, which is
        the media type already sent. Pass more headers through ``extra_headers=``.

        Path Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyId
                 - string
                 - **Yes**
                 - Study canonical identifier


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementresult.v1.2+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID
               * - (extra_headers)
                 - No
                 - Additional headers passed via extra_headers=


        Returns
            ApiResponse
            
            **200** Success - CreativeTestingStudyResultV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - studyId
                 - string
                 - Study canonical identifier
               * - totalResponses
                 - number
                 - Total survey responses received
               * - surveyResponses
                 - array[SurveyResponseResultV1M2]
                 - Detailed response rates by segment

            
            SurveyResponseResultV1M2:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - questionId
                 - string
                 - Survey question identifier
               * - responseId
                 - string
                 - Response option identifier
               * - segment
                 - string
                 - Audience segment
               * - count
                 - integer
                 - Number of responses
               * - rate
                 - number
                 - Response rate (0-1)


        **Error Responses** (application/vnd.measurementresult.v1.2+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``studyId`` (str): Study canonical identifier. [required, path]
            - ``version`` (str): Media type version, ``1.2``. [optional, default: 1.2]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers (contract requires Accept). [optional]

        Returns
            ApiResponse with creative testing study results.
        """
        media_type = 'application/vnd.measurementresult.v' + version + '+json'
        headers = {'Accept': media_type}
        headers.update(kwargs.pop('extra_headers', {}))
        return self._request(fill_query_params(kwargs.pop('path'), studyId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/omnichannelMetrics', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_omnichannel_metrics_studies(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Lists omnichannel metrics studies. Read only. Supports versions 1.2 and 1.3.

        OperationId: GetDSPOmnichannelMetricsStudies

        Query Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyIds
                 - array[string]
                 - No
                 - Study IDs to filter. Max 100.
               * - advertiserId
                 - string
                 - No
                 - Advertiser ID filter.
               * - maxResults
                 - integer
                 - No
                 - Max results per page.
               * - nextToken
                 - string
                 - No
                 - Pagination token.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - PaginatedDSPOmnichannelMetricsStudiesV1 / V1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - measurements
                 - array[DSPOmnichannelMetricsStudyV1 / V1M1]
                 - Array of omnichannel metrics studies
               * - nextToken
                 - string
                 - Pagination token

            
            DSPOmnichannelMetricsStudyV1 (allOf BaseStudyV1 + DSPCampaignMeasurementMetadataV1 + DSPOmnichannelMetricsMetadataV1M2):
            DSPOmnichannelMetricsStudyV1M1 (allOf BaseStudyV1M1 + DSPCampaignMeasurementMetadataV1M1 + DSPOmnichannelMetricsMetadataV1M2):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Study canonical identifier (immutable, required for update)
               * - name
                 - string
                 - Study name
               * - status
                 - StudyStatusV1
                 - Enum: APPROVED, CANCELLED, DRAFT, ENDED, INFEASIBLE, PENDING, REJECTED, RUNNING
               * - submissionType
                 - StudySubmissionTypeV1
                 - Enum: DRAFT, SUBMISSION (write-only)
               * - advertiserId
                 - string
                 - Associated advertiser (immutable)
               * - orderIds
                 - array[string]
                 - Order IDs. Min 1, max 100.
               * - excludedLineItemIds
                 - array[string]
                 - Excluded line items. Max 100.
               * - brandIds
                 - array[string]
                 - Canonical brand IDs for off-Amazon tracking. Max 100.
               * - surveyId
                 - string
                 - Associated survey ID
               * - vendorProductId
                 - string
                 - Vendor product ID
               * - createDate
                 - string (date-time)
                 - Creation UTC (read-only)
               * - lastUpdatedDate
                 - string (date-time)
                 - Last update UTC (read-only)
               * - startDate
                 - string (date-time)
                 - Start date UTC (read-only)
               * - endDate
                 - string (date-time)
                 - End date UTC (read-only)
               * - reviewDate
                 - string (date-time)
                 - Review date UTC (read-only)
               * - comment
                 - string
                 - Approver comment (read-only)
               * - statusReasons
                 - array[string]
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - Enum: AVAILABLE (read-only)
               * - externalReferenceId
                 - string
                 - Vendor reference (optional)
               * - links
                 - array[ResourceLinkV1M1]
                 - v1.1+ only: Resource links (read-only)
               * - rejectionReasons
                 - array[string]
                 - Deprecated, use statusReasons


        **Error Responses** (application/vnd.studymanagement.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1.2`` or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with paginated omnichannel metrics studies.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/omnichannelMetrics', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_omnichannel_metrics_studies(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Creates omnichannel metrics studies. The body carries a list (max 1), hence the 207 multi-status.

        OperationId: CreateDSPOmnichannelMetricsStudies

        Request Body [Required]
            Version 1.2: application/vnd.studymanagement.v1.2+json
            Version 1.3: application/vnd.studymanagement.v1.3+json
            
            Array of DSPOmnichannelMetricsStudyV1 / V1M1 (minItems: 1, maxItems: 1):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - name
                 - string
                 - **Yes**
                 - Study name
               * - advertiserId
                 - string
                 - **Yes**
                 - Advertiser identifier (immutable)
               * - surveyId
                 - string
                 - **Yes**
                 - Survey canonical identifier
               * - vendorProductId
                 - string
                 - **Yes**
                 - Vendor product canonical identifier
               * - startDate
                 - string (date-time)
                 - **Yes**
                 - Study start date UTC
               * - endDate
                 - string (date-time)
                 - **Yes**
                 - Study end date UTC
               * - orderIds
                 - array[string]
                 - **Yes**
                 - Order IDs. Min 1, max 100.
               * - excludedLineItemIds
                 - array[string]
                 - No
                 - Excluded line items. Max 100.
               * - brandIds
                 - array[string]
                 - **Yes**
                 - Canonical brand IDs for off-Amazon tracking. Max 100.
               * - submissionType
                 - StudySubmissionTypeV1
                 - No
                 - Enum: DRAFT, SUBMISSION. Default: SUBMISSION. Write-only.
               * - externalReferenceId
                 - string
                 - No
                 - Vendor reference for EXTERNAL_BILLING
               * - status
                 - StudyStatusV1
                 - No
                 - Only required if DRAFT
               * - statusReasons
                 - array[string]
                 - No
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - No
                 - Enum: AVAILABLE (read-only)


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Content-Type
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **207** Multi-Status - StudyResponsesV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - requestId
                 - string
                 - Unique request identifier
               * - responses
                 - array[StudyResponseV1]
                 - Per-study results

            
            StudyResponseV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - studyId
                 - string
                 - Created study ID
               * - status
                 - string
                 - HTTP status code for this study
               * - errors
                 - array[ErrorV1]
                 - Errors if any


        **Error Responses** (application/vnd.studymanagement.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 422
                 - ErrorV1
                 - Validation error
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1.2`` or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above (array with 1 study object). [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with 207 multi-status for omnichannel metrics study creation.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/omnichannelMetrics', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_omnichannel_metrics_studies(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Updates omnichannel metrics studies in bulk. No path parameter: the ids go in the body.

        OperationId: UpdateDSPOmnichannelMetricsStudies

        Request Body [Required]
            Version 1.2: application/vnd.studymanagement.v1.2+json
            Version 1.3: application/vnd.studymanagement.v1.3+json
            
            Array of DSPOmnichannelMetricsStudyV1 / V1M1 (each requires `id` field):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - id
                 - string
                 - **Yes**
                 - Study canonical identifier
               * - name
                 - string
                 - **Yes**
                 - Study name
               * - advertiserId
                 - string
                 - **Yes**
                 - Advertiser identifier (immutable)
               * - surveyId
                 - string
                 - **Yes**
                 - Survey canonical identifier
               * - vendorProductId
                 - string
                 - **Yes**
                 - Vendor product canonical identifier
               * - startDate
                 - string (date-time)
                 - **Yes**
                 - Study start date UTC
               * - endDate
                 - string (date-time)
                 - **Yes**
                 - Study end date UTC
               * - orderIds
                 - array[string]
                 - **Yes**
                 - Order IDs. Min 1, max 100.
               * - excludedLineItemIds
                 - array[string]
                 - No
                 - Excluded line items. Max 100.
               * - brandIds
                 - array[string]
                 - **Yes**
                 - Canonical brand IDs for off-Amazon tracking. Max 100.
               * - submissionType
                 - StudySubmissionTypeV1
                 - No
                 - Enum: DRAFT, SUBMISSION. Default: SUBMISSION. Write-only.
               * - externalReferenceId
                 - string
                 - No
                 - Vendor reference for EXTERNAL_BILLING
               * - status
                 - StudyStatusV1
                 - No
                 - Only required if DRAFT
               * - statusReasons
                 - array[string]
                 - No
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - No
                 - Enum: AVAILABLE (read-only)


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Content-Type
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **207** Multi-Status - StudyResponsesV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - requestId
                 - string
                 - Unique request identifier
               * - responses
                 - array[StudyResponseV1]
                 - Per-study update results

            
            StudyResponseV1: studyId, status, errors[]

        **Error Responses** (application/vnd.studymanagement.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 422
                 - ErrorV1
                 - Validation error
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1.2`` or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above (array of study objects with id). [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with 207 multi-status for omnichannel metrics study updates.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/omnichannelMetrics/{}/result', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_omnichannel_metrics_result(self, studyId, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Reads the result of an omnichannel metrics study.

        OperationId: GetDSPOmnichannelMetricsStudyResult

        The contract declares **no success response** for this route: ``responses`` is empty.
        Expect the documented 400/401/403/404, and treat any body as undocumented.

        Path Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyId
                 - string
                 - **Yes**
                 - Study canonical identifier


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementresult.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID
               * - (extra_headers)
                 - No
                 - Additional headers passed via extra_headers=


        Returns
            ApiResponse
            
            Success code **not declared** in the contract.
            
            **Error Responses** (application/vnd.measurementresult.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``studyId`` (str): Study canonical identifier. [required, path]
            - ``version`` (str): Media type version, ``1.2`` or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse - success response not defined in contract; errors follow standard format.
        """
        media_type = 'application/vnd.measurementresult.v' + version + '+json'
        headers = {'Accept': media_type}
        headers.update(kwargs.pop('extra_headers', {}))
        return self._request(fill_query_params(kwargs.pop('path'), studyId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/measurement/studies', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_studies(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Lists studies across the measurement programme. Read only. No /dsp/ here.
        Supports versions 1, 1.1, 1.2, 1.3.

        OperationId: GetMeasurementStudies

        Query Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyIds
                 - array[string]
                 - No
                 - Study IDs to filter. Max 100.
               * - advertiserId
                 - string
                 - No
                 - Advertiser ID filter.
               * - maxResults
                 - integer
                 - No
                 - Max results per page.
               * - nextToken
                 - string
                 - No
                 - Pagination token.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - PaginatedMeasurementStudiesV1 / V1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - measurements
                 - array[MeasurementStudyV1 / V1M1]
                 - Array of studies (all types)
               * - nextToken
                 - string
                 - Pagination token

            
            MeasurementStudyV1 (allOf BaseStudyV1 + DSPCampaignMeasurementMetadataV1 + oneOf DSPBrandLiftMetadataV1, DSPOmnichannelMetricsMetadataV1M2):
            MeasurementStudyV1M1 (allOf BaseStudyV1M1 + DSPCampaignMeasurementMetadataV1M1 + oneOf DSPBrandLiftMetadataV1M1, DSPOmnichannelMetricsMetadataV1M2):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Study canonical identifier
               * - name
                 - string
                 - Study name
               * - status
                 - StudyStatusV1
                 - Enum: APPROVED, CANCELLED, DRAFT, ENDED, INFEASIBLE, PENDING, REJECTED, RUNNING
               * - submissionType
                 - StudySubmissionTypeV1
                 - Enum: DRAFT, SUBMISSION (write-only)
               * - advertiserId
                 - string
                 - Associated advertiser (immutable)
               * - orderIds
                 - array[string]
                 - Order IDs. Min 1, max 100.
               * - excludedLineItemIds
                 - array[string]
                 - Excluded line items. Max 100.
               * - benchmarkCategory
                 - BenchmarkCategoryV1
                 - Brand lift only: 30+ categories
               * - brandName
                 - string
                 - Study brand name
               * - peerNames
                 - array[string]
                 - Peer names. Max 100.
               * - productCategory
                 - string
                 - Product category
               * - brandIds
                 - array[string]
                 - Omnichannel only: Canonical brand IDs. Max 100.
               * - verb
                 - string
                 - v1.1+ brand lift only: Verb for survey questions
               * - surveyId
                 - string
                 - Associated survey ID
               * - vendorProductId
                 - string
                 - Vendor product ID
               * - createDate
                 - string (date-time)
                 - Creation UTC (read-only)
               * - lastUpdatedDate
                 - string (date-time)
                 - Last update UTC (read-only)
               * - startDate
                 - string (date-time)
                 - Start date UTC (read-only)
               * - endDate
                 - string (date-time)
                 - End date UTC (read-only)
               * - reviewDate
                 - string (date-time)
                 - Review date UTC (read-only)
               * - comment
                 - string
                 - Approver comment (read-only)
               * - statusReasons
                 - array[string]
                 - Status reasons (read-only)
               * - studyResultStatus
                 - string
                 - Enum: AVAILABLE (read-only)
               * - externalReferenceId
                 - string
                 - Vendor reference (optional)
               * - links
                 - array[ResourceLinkV1M1]
                 - v1.1+ only: Resource links (read-only)
               * - rejectionReasons
                 - array[string]
                 - Deprecated, use statusReasons


        **Error Responses** (application/vnd.studymanagement.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1``, ``1.1``, ``1.2``, or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with paginated studies across all measurement types.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/measurement/studies', method='DELETE',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_studies(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Deletes studies. The ids go in the query, not in the path.

        OperationId: DeleteMeasurementStudies

        Query Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyIds
                 - array[string]
                 - **Yes**
                 - Study IDs to delete. Min 1, max 100.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **207** Multi-Status - StudyResponsesV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - requestId
                 - string
                 - Unique request identifier
               * - responses
                 - array[StudyResponseV1]
                 - Per-study deletion results

            
            StudyResponseV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - studyId
                 - string
                 - Deleted study ID
               * - status
                 - string
                 - HTTP status code for this study
               * - errors
                 - array[ErrorV1]
                 - Errors if any


        **Error Responses** (application/vnd.studymanagement.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 422
                 - ErrorV1
                 - Validation error
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1``, ``1.1``, ``1.2``, or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with 207 multi-status for study deletions.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/measurement/studies/brandLift/{}/result', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_brand_lift_result(self, studyId, version: str = "1.1", **kwargs) -> ApiResponse:
        r"""
        Reads the result of a brand lift study. Note this one is on /measurement, not
        /dsp/measurement, and only answers v1 and v1.1.

        OperationId: GetBrandLiftStudyResult

        Path Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - studyId
                 - string
                 - **Yes**
                 - Study canonical identifier


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementresult.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID
               * - (extra_headers)
                 - No
                 - Additional headers passed via extra_headers=


        Returns
            ApiResponse
            
            **200** Success - BrandLiftStudyResultV1 / V1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - studyId
                 - string
                 - Study canonical identifier
               * - totalResponses
                 - number
                 - Total survey responses received
               * - brandLiftSummary
                 - array[BrandLiftSummaryV1 / V1M1]
                 - Brand lift summary per objective
               * - surveyResponses
                 - array[SurveyResponseResultV1 / V1M1]
                 - Detailed response rates by segment

            
            BrandLiftSummaryV1 / V1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - adExposedGroupRate
                 - number
                 - Ad exposed group response rate
               * - benchmarkLiftRate
                 - number
                 - Benchmark lift rate for product category
               * - controlGroupRate
                 - number
                 - Control group response rate
               * - qualifyingResponses
                 - array[string]
                 - Qualifying responses for brand lift
               * - questionObjective
                 - SurveyQuestionObjectiveTypeV1 / V1M1
                 - Survey question objective
               * - questionText
                 - string
                 - Survey question text
               * - statisticalSignificance
                 - number
                 - Significance percentage of achieved brand lift


        **Error Responses** (application/vnd.measurementresult.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``studyId`` (str): Study canonical identifier. [required, path]
            - ``version`` (str): Media type version, ``1`` or ``1.1``. [optional, default: 1.1]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with brand lift study results (v1/v1.1).
        """
        media_type = 'application/vnd.measurementresult.v' + version + '+json'
        headers = {'Accept': media_type}
        headers.update(kwargs.pop('extra_headers', {}))
        return self._request(fill_query_params(kwargs.pop('path'), studyId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/measurement/studies/surveys', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_surveys(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Lists surveys. Read only. Supports versions 1, 1.1, 1.2, 1.3.

        OperationId: GetMeasurementSurveys

        Query Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - surveyIds
                 - array[string]
                 - No
                 - Survey IDs to filter. Max 100.
               * - studyId
                 - string
                 - No
                 - Study ID filter.
               * - maxResults
                 - integer
                 - No
                 - Max results per page.
               * - nextToken
                 - string
                 - No
                 - Pagination token.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - PaginatedMeasurementSurveysV1 / V1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - measurements
                 - array[MeasurementSurveyV1 / V1M1]
                 - Array of surveys
               * - nextToken
                 - string
                 - Pagination token

            
            MeasurementSurveyV1 / V1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Survey canonical identifier
               * - name
                 - string
                 - Survey name
               * - status
                 - StudyStatusV1
                 - Enum: APPROVED, CANCELLED, DRAFT, ENDED, INFEASIBLE, PENDING, REJECTED, RUNNING
               * - vendorProductId
                 - string
                 - Associated vendor product
               * - studyType
                 - StudyTypeV1M2
                 - Enum: AUDIENCE_RESEARCH, BRAND_LIFT, CREATIVE_TESTING, OMNICHANNEL_METRICS
               * - createDate
                 - string (date-time)
                 - Creation UTC (read-only)
               * - lastUpdatedDate
                 - string (date-time)
                 - Last update UTC (read-only)
               * - questions
                 - array[SurveyQuestionV1]
                 - Survey questions
               * - links
                 - array[ResourceLinkV1M1]
                 - v1.1+ only: Resource links (read-only)


        **Error Responses** (application/vnd.studymanagement.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1``, ``1.1``, ``1.2``, or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with paginated surveys.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/measurement/studies/surveys', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_surveys(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Creates surveys in bulk. The body carries a list (max 1), hence the 207 multi-status.

        OperationId: CreateMeasurementSurveys

        Request Body [Required]
            Version 1.0: application/vnd.studymanagement.v1+json
            Version 1.1: application/vnd.studymanagement.v1.1+json
            Version 1.2: application/vnd.studymanagement.v1.2+json
            Version 1.3: application/vnd.studymanagement.v1.3+json
            
            Array of MeasurementSurveyV1 / V1M1 (minItems: 1, maxItems: 1):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - name
                 - string
                 - **Yes**
                 - Survey name
               * - vendorProductId
                 - string
                 - **Yes**
                 - Vendor product canonical identifier
               * - studyType
                 - StudyTypeV1M2
                 - **Yes**
                 - Enum: AUDIENCE_RESEARCH, BRAND_LIFT, CREATIVE_TESTING, OMNICHANNEL_METRICS
               * - questions
                 - array[SurveyQuestionV1]
                 - **Yes**
                 - Survey questions. Min 1.
               * - status
                 - StudyStatusV1
                 - No
                 - Only required if DRAFT

            
            SurveyQuestionV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - questionId
                 - string
                 - **Yes**
                 - Question identifier
               * - questionText
                 - string
                 - **Yes**
                 - Question text
               * - type
                 - SurveyQuestionTypeV1
                 - **Yes**
                 - Enum: SINGLE_SELECT, MULTI_SELECT, OPEN_TEXT
               * - responses
                 - array[string]
                 - **Yes**
                 - Response options. Min 2 for select types.
               * - objective
                 - SurveyQuestionObjectiveTypeV1
                 - v1.1+ brand lift only
                 - Objective type for brand lift
               * - verb
                 - string
                 - v1.1+ brand lift only
                 - Verb for question construction


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Content-Type
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **207** Multi-Status - SurveyResponsesV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - requestId
                 - string
                 - Unique request identifier
               * - responses
                 - array[SurveyResponseV1]
                 - Per-survey results

            
            SurveyResponseV1: surveyId, status, errors[]

        **Error Responses** (application/vnd.studymanagement.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 422
                 - ErrorV1
                 - Validation error
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1``, ``1.1``, ``1.2``, or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above (array with 1 survey object). [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with 207 multi-status for survey creation.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/measurement/studies/surveys', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_surveys(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Updates surveys in bulk. No path parameter: the ids go in the body.

        OperationId: UpdateMeasurementSurveys

        Request Body [Required]
            Version 1.0: application/vnd.studymanagement.v1+json
            Version 1.1: application/vnd.studymanagement.v1.1+json
            Version 1.2: application/vnd.studymanagement.v1.2+json
            Version 1.3: application/vnd.studymanagement.v1.3+json
            
            Array of MeasurementSurveyV1 / V1M1 (each requires `id` field):
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - id
                 - string
                 - **Yes**
                 - Survey canonical identifier
               * - name
                 - string
                 - **Yes**
                 - Survey name
               * - vendorProductId
                 - string
                 - **Yes**
                 - Vendor product canonical identifier
               * - studyType
                 - StudyTypeV1M2
                 - **Yes**
                 - Enum: AUDIENCE_RESEARCH, BRAND_LIFT, CREATIVE_TESTING, OMNICHANNEL_METRICS
               * - questions
                 - array[SurveyQuestionV1]
                 - **Yes**
                 - Survey questions. Min 1.
               * - status
                 - StudyStatusV1
                 - No
                 - Only required if DRAFT

            
            SurveyQuestionV1: questionId, questionText, type, responses[], objective (v1.1+), verb (v1.1+)

        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Content-Type
                 - Yes
                 - application/vnd.studymanagement.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **207** Multi-Status - SurveyResponsesV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - requestId
                 - string
                 - Unique request identifier
               * - responses
                 - array[SurveyResponseV1]
                 - Per-survey update results

            
            SurveyResponseV1: surveyId, status, errors[]

        **Error Responses** (application/vnd.studymanagement.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 422
                 - ErrorV1
                 - Validation error
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1``, ``1.1``, ``1.2``, or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above (array of survey objects with id). [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with 207 multi-status for survey updates.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/measurement/vendorProducts/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_vendor_products(self, version: str = "1.1", **kwargs) -> ApiResponse:
        r"""
        Lists the vendor products of the account. Read only despite the POST.

        OperationId: GetVendorProducts

        Request Body [Required]
            application/vnd.measurementvendor.v1.1+json
            
            VendorProductListRequestV1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - vendorProductIds
                 - array[string]
                 - No
                 - Vendor product IDs to filter. Max 50 items.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementvendor.v1.1+json
               * - Content-Type
                 - Yes
                 - application/vnd.measurementvendor.v1.1+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - PaginatedVendorProductsV1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - vendorProducts
                 - array[VendorProductV1M1]
                 - Array of vendor products
               * - nextToken
                 - string
                 - Pagination token for next page

            
            VendorProductV1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Vendor product canonical identifier
               * - name
                 - string
                 - Vendor product name
               * - description
                 - string
                 - Vendor product description
               * - vendorType
                 - VendorTypeV1M1
                 - Enum: AMAZON, OMNICHANNEL_METRICS
               * - studyTypes
                 - array[StudyTypeV1M2]
                 - Enum: AUDIENCE_RESEARCH, BRAND_LIFT, CREATIVE_TESTING, OMNICHANNEL_METRICS
               * - locales
                 - array[MeasurementLocaleV1]
                 - Supported locales. Enum: DE_DE, EN_CA, EN_GB, EN_US, ES_ES, ES_MX, FR_FR, IT_IT, PT_BR
               * - externalReferenceIdRequired
                 - boolean
                 - Whether vendor reference ID is required
               * - benchmarkCategoryRequired
                 - boolean
                 - Whether benchmark category is required


        **Error Responses** (all application/vnd.measurementvendor.v1.1+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1`` or ``1.1``. [optional, default: 1.1]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with paginated vendor products.
        """
        media_type = 'application/vnd.measurementvendor.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/measurement/vendorProducts/omnichannelMetrics/brands/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_omnichannel_metrics_brands(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Lists the brands available for omnichannel metrics. Its media type is
        ocmbrands, not measurementvendor.

        OperationId: GetOcmBrands

        Request Body [Required]
            application/vnd.ocmbrands.v1.3+json
            
            OcmBrandsListRequestV1M3:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Required**
                 - **Description**
               * - brandIds
                 - array[string]
                 - No
                 - Brand IDs to filter. Max 50 items.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.ocmbrands.v{version}+json
               * - Content-Type
                 - Yes
                 - application/vnd.ocmbrands.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - PaginatedOcmBrandsV1M3:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - brands
                 - array[OcmBrandV1M3]
                 - Array of omnichannel metric brands
               * - nextToken
                 - string
                 - Pagination token for next page

            
            OcmBrandV1M3:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - brandId
                 - string
                 - Canonical brand identifier
               * - brandName
                 - string
                 - Brand display name
               * - marketplaceId
                 - MarketplaceIdV1
                 - Enum: AT_AE, AU_AE, BE_NL, BR_BE, CA_EN, CA_FR, DE_DE, EG_AE, ES_ES, FR_FR, GB_EN, IN_EN, IT_IT, JP_JP, MX_ES, NL_NL, PL_PL, SA_AE, SE_SV, SG_EN, TR_TR, US_EN, AE_AR
               * - brandEntityId
                 - string
                 - DSP Rodeo entity ID for the brand


        **Error Responses** (all application/vnd.ocmbrands.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1.2`` or ``1.3``. [optional, default: 1.3]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``body`` (dict): Request body as described above. [required]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with paginated omnichannel metric brands.
        """
        media_type = 'application/vnd.ocmbrands.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/measurement/vendorProducts/policies', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_vendor_product_policies(self, version: str = "1.1", **kwargs) -> ApiResponse:
        r"""
        Reads the policies of the vendor products.

        OperationId: GetVendorProductPolicies

        Query Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - vendorProductIds
                 - array[string]
                 - No
                 - Vendor product IDs to filter. Max 50 items.
               * - maxResults
                 - integer
                 - No
                 - Max results per page. Range [1,100], default 10.
               * - nextToken
                 - string
                 - No
                 - Pagination token from previous request.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementvendor.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - PaginatedVendorProductPoliciesV1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - vendorProductPolicies
                 - array[VendorProductPolicyV1]
                 - Array of vendor product policies
               * - nextToken
                 - string
                 - Pagination token for next page

            
            VendorProductPolicyV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - vendorProductId
                 - string
                 - Vendor product canonical identifier
               * - leadTime
                 - integer
                 - Days required for measurement configuration
               * - minimumStudyLength
                 - integer
                 - Minimum required study length in days
               * - maximumStudyLength
                 - integer
                 - Maximum required study length in days
               * - minimumOrders
                 - integer
                 - Minimum number of orders required
               * - maximumOrders
                 - integer
                 - Maximum number of orders allowed
               * - minimumPeerNames
                 - integer
                 - Minimum number of peer names required
               * - maximumPeerNames
                 - integer
                 - Maximum number of peer names allowed
               * - minimumSurveyQuestions
                 - integer
                 - Minimum number of survey questions required
               * - maximumSurveyQuestions
                 - integer
                 - Maximum number of survey questions allowed
               * - externalReferenceIdRequired
                 - boolean
                 - Whether vendor reference ID is required
               * - benchmarkCategoryRequired
                 - boolean
                 - Whether benchmark category is required
               * - customQuestionAllowed
                 - boolean
                 - Whether custom survey questions are allowed


        **Error Responses** (all application/vnd.measurementvendor.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1`` or ``1.1``. [optional, default: 1.1]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with paginated vendor product policies.
        """
        media_type = 'application/vnd.measurementvendor.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/measurement/vendorProducts/surveyQuestionTemplates', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_survey_question_templates(self, version: str = "1.1", **kwargs) -> ApiResponse:
        r"""
        Lists the survey question templates.

        OperationId: GetVendorProductSurveyQuestionTemplates

        Query Parameters
            .. list-table::
               :header-rows: 1

               * - **Parameter**
                 - **Type**
                 - **Required**
                 - **Description**
               * - vendorProductIds
                 - array[string]
                 - No
                 - Vendor product IDs to filter. Max 50 items.
               * - surveyQuestionTemplateIds
                 - array[string]
                 - No
                 - Survey question template IDs to filter. Max 50 items.
               * - maxResults
                 - integer
                 - No
                 - Max results per page. Range [1,100], default 10.
               * - nextToken
                 - string
                 - No
                 - Pagination token from previous request.


        Headers
            .. list-table::
               :header-rows: 1

               * - **Header**
                 - **Required**
                 - **Description**
               * - Accept
                 - Yes
                 - application/vnd.measurementvendor.v{version}+json
               * - Amazon-Advertising-API-Scope
                 - Yes
                 - Profile ID (DSP entity)
               * - Amazon-Ads-AccountId
                 - Yes
                 - Advertiser account ID


        Returns
            ApiResponse
            
            **200** Success - PaginatedSurveyQuestionTemplatesV1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - surveyQuestionTemplates
                 - array[SurveyQuestionTemplateV1M1]
                 - Array of survey question templates
               * - nextToken
                 - string
                 - Pagination token for next page

            
            SurveyQuestionTemplateV1M1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - id
                 - string
                 - Survey question template canonical identifier
               * - locale
                 - MeasurementLocaleV1
                 - Enum: DE_DE, EN_CA, EN_GB, EN_US, ES_ES, ES_MX, FR_FR, IT_IT, PT_BR
               * - questionText
                 - string
                 - Survey question text with placeholders
               * - type
                 - SurveyQuestionTypeV1M1
                 - Enum: FREE_TEXT, MULTI_SELECT, RATING, SINGLE_SELECT, SINGLE_SELECT_GRID
               * - category
                 - SurveyQuestionCategoryV1M1
                 - Question category
               * - subCategory
                 - SurveyQuestionSubCategoryV1M1
                 - Enum: BEHAVIOR, DEMOGRAPHIC, PURCHASE_HISTORY (when applicable)
               * - objectiveType
                 - SurveyQuestionObjectiveTypeV1M1
                 - Enum: AD_RECALL, AGE, AMAZON_SERVICE_USAGE, ATTITUDES, AWARENESS, BEHAVIORS, CHILDREN_IN_HOUSEHOLD, CONSIDERATION, EDUCATION, ETHNICITY, FAMILIARITY, FAVORABILITY, GENDER, HOUSEHOLD_INCOME, HOUSEHOLD_SIZE, INTENT, IN_MARKET_STATUS, PREFERENCE, PURCHASE_FREQUENCY, PURCHASE_HISTORY, PURCHASE_LOCATION, TIME_ONLINE, TV_MEDIA_CONSUMPTION, UNAIDED_AWARENESS (24 values)
               * - qualifyingResponses
                 - array[string]
                 - Pre-defined qualifying responses with placeholders
               * - questionResponses
                 - array[string]
                 - Pre-defined question responses with placeholders
               * - placeholderCandidates
                 - array[SurveyQuestionPlaceholderCandidateV1]
                 - Placeholder definitions with allowed values/ranges
               * - minimumQuestionResponses
                 - integer
                 - Minimum responses required (when not pre-defined)
               * - maximumQuestionResponses
                 - integer
                 - Maximum responses allowed (when not pre-defined)
               * - minimumQualifyingResponses
                 - integer
                 - Minimum qualifying responses required (when not pre-defined)
               * - maximumQualifyingResponses
                 - integer
                 - Maximum qualifying responses allowed (when not pre-defined)
               * - priority
                 - integer
                 - Question priority for ordering (lower = higher priority)
               * - vendorProductId
                 - string
                 - Associated vendor product identifier

            
            SurveyQuestionPlaceholderCandidateV1:
            
            .. list-table::
               :header-rows: 1

               * - **Field**
                 - **Type**
                 - **Description**
               * - fieldName
                 - string
                 - Placeholder field name
               * - valueType
                 - PlaceholderValueTypeV1
                 - Enum: STRING, INTEGER
               * - allowedValues
                 - array[SurveyQuestionPlaceholderAllowedValueV1]
                 - Allowed values with parent dependencies
               * - allowedValueRanges
                 - array[SurveyQuestionPlaceholderAllowedRangeV1]
                 - Allowed integer ranges with parent dependencies
               * - defaultValues
                 - array[string]
                 - Default values appended to list
               * - inferredFields
                 - array[string]
                 - Fields where values are inferred from
               * - allowCustomValue
                 - boolean
                 - Whether custom values are allowed
               * - maximumValueLength
                 - integer
                 - Maximum character length per value
               * - minimumValueLength
                 - integer
                 - Minimum character length per value


        **Error Responses** (all application/vnd.measurementvendor.v{version}+json):
            .. list-table::
               :header-rows: 1

               * - **Code**
                 - **Schema**
                 - **Example**
               * - 400
                 - ErrorV1
                 - Malformed JSON
               * - 401
                 - ErrorV1
                 - Unauthenticated Request
               * - 403
                 - ErrorV1
                 - Entity not allowed
               * - 404
                 - ErrorV1
                 - Resource Not Found
               * - 415
                 - ErrorV1
                 - Invalid accept header
               * - 429
                 - ErrorV1
                 - Too Many Requests
               * - 500
                 - ErrorV1
                 - Internal Server Error


        Keyword Args
            - ``version`` (str): Media type version, ``1`` or ``1.1``. [optional, default: 1.1]
            - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]
            - ``extra_headers`` (dict): Additional headers. [optional]

        Returns
            ApiResponse with paginated survey question templates.
        """
        media_type = 'application/vnd.measurementvendor.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)
