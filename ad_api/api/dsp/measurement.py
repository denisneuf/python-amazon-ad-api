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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the eligibility.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the eligibility.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.1``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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

        Query Params

        - ``studyIds``, ``advertiserId``, ``maxResults``, ``nextToken``. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the studies.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, not 207: this one is singular.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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

        The contract declares ``Accept`` as a **required** header on this route, which is
        the media type already sent. Pass more headers through ``extra_headers=``.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the result.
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
        Lists brand lift studies. Read only. This is the widest one: four versions.

        Query Params

        - ``studyIdFilters``, ``advertiserId``, ``maxResults``, ``nextToken``. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the studies.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/brandLift', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_brand_lift_studies(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Creates brand lift studies. The body carries a list, hence the 207.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per study.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Query Params

        - ``studyIds``, ``advertiserId``, ``maxResults``, ``nextToken``. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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
        Reads the result of a creative testing study. ``Accept`` is a required header
        in the contract; pass extras through ``extra_headers=``.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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
        Lists omnichannel metrics studies. Read only.

        Query Params

        - ``studyIds``, ``advertiserId``, ``maxResults``, ``nextToken``. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/measurement/studies/omnichannelMetrics', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_omnichannel_metrics_studies(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Creates omnichannel metrics studies.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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
        Updates omnichannel metrics studies in bulk.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        The contract declares **no success response** for this route: ``responses`` is empty.
        Expect the documented 400/401/403/404, and treat any body as undocumented.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, success code **not declared** in the contract.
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

        Query Params

        - ``studyIds``, ``advertiserId``, ``maxResults``, ``nextToken``. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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

        Query Params

        - ``studyIds``. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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
        Lists surveys. Read only.

        Query Params

        - ``surveyIds``, ``studyId``, ``maxResults``, ``nextToken``. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
        """
        media_type = 'application/vnd.studymanagement.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/measurement/studies/surveys', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_surveys(self, version: str = "1.3", **kwargs) -> ApiResponse:
        r"""
        Creates surveys in bulk.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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
        Updates surveys in bulk.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Query Params

        - ``maxResults``, ``nextToken``. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1.2``, ``1.3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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

        Query Params

        - ``vendorProductIds``, ``maxResults``, ``nextToken``. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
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

        Query Params

        - ``vendorProductIds``, ``surveyQuestionTemplateIds``, ``maxResults``,
          ``nextToken``. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``, ``1.1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
        """
        media_type = 'application/vnd.measurementvendor.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)
