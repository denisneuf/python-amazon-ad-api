"""Conversions /accounts/{accountId}/dsp.

Contract: Conversions API 3.0, the *Conversions* entry at the first level of
*Amazon DSP*. Everything lives under ``/accounts/{accountId}/dsp/``: ad tags,
conversion definitions, ad tag event associations, mobile measurement partner
registrations, and the conversion associations of orders.

Only ``Amazon-Advertising-API-ClientId`` is required here. ``Scope`` and
``Amazon-Ads-AccountId`` are optional, and the manager header appears on some
of the routes. The account id goes **in the path**, not in a header.

**207 is the common success code**, not 200: the bulk routes answer one result
per item, which is the whole point of ``MultiStatus``. A few routes still answer
200, and the delete of the mobile measurement partner registrations is one of
them.

Several bodies accept more than one version of the media type. ``version`` picks
it, and the answer follows the same one on the routes that echo the body.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspConversions(Client):
    r"""Conversions - /accounts/{accountId}/dsp

    Documentation: https://advertising.amazon.com/API/docs/en-us/conversions
    """

    @sp_endpoint('/accounts/{}/dsp/amazonAdTag', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_amazon_ad_tag(self, accountId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the Amazon ad tag of the account. Read only.
        
                Returns
                    200, `vnd.dspamazonadtags`.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the ad tag.
        """
        media_type = 'application/vnd.dspamazonadtags.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), accountId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/adTagEvents/{}/list', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_ad_tag_events(self, accountId, adTagId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the events of an ad tag. Read only.
        
                Query Params
        
                - ``searchTerm``, ``startDateTime``, ``endDateTime``,
                  ``maxResults``, ``nextToken``. [optional]
        
                Returns
                    200, `vnd.dspamazonadtagevents`.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the events.
        """
        media_type = 'application/vnd.dspamazonadtagevents.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), accountId, adTagId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/conversionDefinitions', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_conversion_definitions(self, accountId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates conversion definitions. There is no single-create route: the
                body carries a list, which is why the answer is 207.
        
                Returns
                    207, one answer per definition.

        Keyword Args

        - ``version`` (str): the version in the media type, one of ``1``, ``2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per definition.
        """
        media_type = 'application/vnd.dspconversiondefinition.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/conversionDefinitions', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_conversion_definitions(self, accountId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates conversion definitions in bulk.
        
                Returns
                    207, one answer per definition.

        Keyword Args

        - ``version`` (str): the version in the media type, one of ``1``, ``2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dspconversiondefinition.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/conversionDefinitions/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_conversion_definitions(self, accountId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Deletes conversion definitions in bulk.
        
                Returns
                    207, one answer per definition.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dspuserdeletionrequest.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/conversionDefinitions/eventData', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def import_conversion_event_data(self, accountId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Imports conversion event data.
        
                Returns
                    207, one answer per event.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dspconversioneventimport.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/conversionDefinitions/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_conversion_definitions(self, accountId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists conversion definitions. Read only, `POST` because the filter goes in
                the body. The request body and the answer use the same type.
        
                Returns
                    200, with the list.

        Keyword Args

        - ``version`` (str): the version in the media type, one of ``1``, ``2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the definitions.
        """
        media_type = 'application/vnd.dspconversiondefinition.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/conversionDefinitions/{}/adTagEventAssociations', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_ad_tag_event_associations(self, accountId, conversionDefinitionId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the ad tag event associations of a conversion definition.
        
                Returns
                    200.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the associations.
        """
        media_type = 'application/vnd.dspconversionadtageventassociation.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), accountId, conversionDefinitionId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/conversionDefinitions/{}/adTagEventAssociations', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_ad_tag_event_associations(self, accountId, conversionDefinitionId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates ad tag event associations for a conversion definition.
        
                Returns
                    200, not 207.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
        """
        media_type = 'application/vnd.dspconversionadtageventassociation.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId, conversionDefinitionId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/conversionDefinitions/{}/mobileMeasurementPartnerAppRegistration', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_mmp_app_registration(self, accountId, conversionDefinitionId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the mobile measurement partner app registration of a conversion
                definition.
        
                Returns
                    200.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
        """
        media_type = 'application/vnd.dspassociatedmobilemeasurementpartnerappregistration.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), accountId, conversionDefinitionId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/mobileMeasurementPartners', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_mmp_registrations(self, accountId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Registers mobile measurement partner apps.
        
                Returns
                    207, one answer per registration.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dspmobilemeasurementpartnerappregistration.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/mobileMeasurementPartners', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_mmp_registrations(self, accountId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates mobile measurement partner app registrations.
        
                Returns
                    207, one answer per registration.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dspmobilemeasurementpartnerappregistration.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/mobileMeasurementPartners/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_mmp_registrations(self, accountId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Deletes mobile measurement partner app registrations.
        
                Returns
                    200, not 207, unlike the create and the update.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
        """
        media_type = 'application/vnd.dspmobilemeasurementpartnerappregistration.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/mobileMeasurementPartners/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_mmp_registrations(self, accountId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists mobile measurement partner app registrations. Read only.
        
                Returns
                    200.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the registrations.
        """
        media_type = 'application/vnd.dspmobilemeasurementpartnerappregistration.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/orders/{}/conversionDefinitionAssociations', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_order_conversion_associations(self, accountId, orderId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the conversion definition associations of an order. Read only.
        
                Query Params
        
                - ``maxResults``, ``nextToken``. [optional]
        
                Returns
                    200. Version 3 is the campaign shape, 1 and 2 the order shape.

        Keyword Args

        - ``version`` (str): the version in the media type, one of ``1``, ``2``, ``3``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the associations.
        """
        media_type = ('application/vnd.dspcampaignconversionassociation.v' + version
                      if version >= '3'
                      else 'application/vnd.dsporderconversionassociation.v' + version)
        media_type += '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), accountId, orderId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/orders/{}/conversionDefinitionAssociations', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_order_conversion_associations(self, accountId, orderId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Associates conversion definitions with an order.
        
                Returns
                    207, one answer per association.

        Keyword Args

        - ``version`` (str): the version in the media type, one of ``1``, ``2``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dsporderconversionassociation.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId, orderId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/accounts/{}/dsp/batchOrders/conversionDefinitionAssociations', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def batch_get_conversion_associations(self, accountId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the conversion definition associations of many orders at once. Read
                only despite the POST: the order ids go in the body.
        
                Returns
                    200.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
        """
        media_type = 'application/vnd.dspbatchgetconversiondefinitions.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), accountId),
                             data=body, params=kwargs, headers=headers)
