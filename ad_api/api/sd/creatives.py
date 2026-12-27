from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Creatives(Client):
    @sp_endpoint('/sd/creatives', method='GET', headers=['Amazon-Advertising-API-Scope'])
    def list_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Gets a list of creatives

            query **startIndex**:*integer* | Optional. 0-indexed record offset for the result set. Default value : 0

            query **count**:*integer* | Optional. Number of records to include in the paged response. Defaults to max page size.

            query **adGroupIdFilter**:*string* | Optional. The returned array includes only creatives associated with ad group identifiers matching those specified in the comma-delimited string. Cannot be used in conjunction with the creativeIdFilter parameter.

            query **creativeIdFilter**:*string* | Optional. The returned array includes only creatives with identifiers matching those specified in the comma-delimited string. Cannot be used in conjunction with the adGroupIdFilter parameter.

        Returns:

            ApiResponse

        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/sd/creatives', method='PUT', headers=['Amazon-Advertising-API-Scope'])
    def edit_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Updates one or more creatives.

        Request Body (required)
            Array of CreativeUpdate objects. Each requires:

            creativeType
                (CreativeTypeInCreativeRequest > String): The type of the creative. Enum [ IMAGE, VIDEO ]
            properties
                (CreativeProperties, required): One of:

                HeadlineCreativeProperties
                    User-customizable properties of a creative with headline.

                    headline
                        (string, optional, mutable): A marketing phrase to display on the ad. Max 50 chars.

                LogoCreativeProperties
                    User-customizable properties of a creative with a logo.

                    brandLogo
                        (Image):

                        assetId
                            (string, required): Unique identifier of the image asset from Creative Asset Library.
                        assetVersion
                            (string, required): Identifier of the particular image asset version.
                        croppingCoordinates
                            (object, optional): Cropping coordinates to apply to the image.

                            top
                                (integer, required): Pixel distance from top edge of cropping zone to top edge of original image. Min 0.
                            left
                                (integer, required): Pixel distance from left edge of cropping zone to left edge of original image. Min 0.
                            width
                                (integer, required): Pixel width of the cropping zone. Min 0.
                            height
                                (integer, required): Pixel height of the cropping zone. Min 0.

                CustomImageCreativeProperties
                    User-customizable properties of a custom image creative.

                    rectCustomImage / squareCustomImage
                        (Image): Same structure as brandLogo above.

                VideoCreativeProperties
                    User-customizable properties of a video creative.

                    video
                        (Video):

                        assetId
                            (string, required): Unique identifier of the video asset from Creative Asset Library.
                        assetVersion
                            (string, required): Identifier of the particular video asset version.

        Returns

            ApiResponse

        """
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs)

    @sp_endpoint('/sd/creatives', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def create_creatives(self, **kwargs) -> ApiResponse:
        r"""
        A POST request of one or more creatives.

        Request Body (required)
            Array of CreateCreative objects (min 1, max 100). Each requires:

            adGroupId
                (number, required): Unique identifier for the ad group associated with the creative.
            creativeType
                (CreativeTypeInCreativeRequest > String): The type of the creative. Enum [ IMAGE, VIDEO ]
            properties
                (CreativeProperties, required): One of:

                HeadlineCreativeProperties
                    User-customizable properties of a creative with headline.

                    headline
                        (string, optional, mutable): A marketing phrase to display on the ad. Max 50 chars.

                LogoCreativeProperties
                    User-customizable properties of a creative with a logo.

                    brandLogo
                        (Image):

                        assetId
                            (string, required): Unique identifier of the image asset from Creative Asset Library.
                        assetVersion
                            (string, required): Identifier of the particular image asset version.
                        croppingCoordinates
                            (object, optional): Cropping coordinates to apply to the image.

                            top
                                (integer, required): Pixel distance from top edge of cropping zone to top edge of original image. Min 0.
                            left
                                (integer, required): Pixel distance from left edge of cropping zone to left edge of original image. Min 0.
                            width
                                (integer, required): Pixel width of the cropping zone. Min 0.
                            height
                                (integer, required): Pixel height of the cropping zone. Min 0.

                CustomImageCreativeProperties
                    User-customizable properties of a custom image creative.

                    rectCustomImage / squareCustomImage
                        (Image): Same structure as brandLogo above.

                VideoCreativeProperties
                    User-customizable properties of a video creative.

                    video
                        (Video):

                        assetId
                            (string, required): Unique identifier of the video asset from Creative Asset Library.
                        assetVersion
                            (string, required): Identifier of the particular video asset version.

        Returns
            ApiResponse
        """
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs)

    @sp_endpoint('/sd/moderation/creatives', method='GET', headers=['Amazon-Advertising-API-Scope'])
    def list_moderation_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Gets a list of creative moderations

            query **language**\*:*string* | The language of the returned creative moderation metadata. Available values : en-US, es-MX, zh-CN, es-ES, it-IT, fr-FR, fr-CA, de-DE, ja-JP, ko-KR, en-GB, en-CA, hi-IN, en-IN, en-DE, en-ES, en-FR, en-IT, en-JP, en-AE, ar-AE

            query **startIndex**:*integer* | Optional. 0-indexed record offset for the result set. Default value : 0

            query **count**:*integer* | Optional. Number of records to include in the paged response. Defaults to max page size.

            query **adGroupIdFilter**:*string* | Optional. The returned array includes only creatives associated with ad group identifiers matching those specified in the comma-delimited string. Cannot be used in conjunction with the creativeIdFilter parameter.

            query **creativeIdFilter**:*string* | Optional. The returned array includes only creatives with identifiers matching those specified in the comma-delimited string. Cannot be used in conjunction with the adGroupIdFilter parameter.

        Returns:

            ApiResponse

        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/sd/creatives/preview', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def show_creative_preview(self, **kwargs) -> ApiResponse:
        r"""
        A POST request of one or more creatives.

        Request Body (required)
            CreativePreviewRequest object with:

            creative
                (PreviewCreativeModel, required): Full creative model.

                creativeType
                    (CreativeTypeInCreativeRequest > String): The type of the creative. Enum [ IMAGE, VIDEO ]
                properties
                    (CreativeProperties): One of HeadlineCreativeProperties, LogoCreativeProperties,
                    CustomImageCreativeProperties, VideoCreativeProperties (same structure as create_creatives).

            previewConfiguration
                (CreativePreviewConfiguration, required): Optional configuration for creative preview.

                size
                    (object): The slot dimension to render the creative. Supported pairs:
                    300x250, 650x130, 245x250, 414x125, 600x160, 600x300, 728x90, 980x55,
                    320x50, 970x250, 270x150.

                    width
                        (integer)
                    height
                        (integer)
                products
                    (array): The products to preview. Currently only the first product is previewable.

                    asin
                        (string): The ASIN of the product.
                landingPageURL
                    (string, optional): Preview only. URL where customers land after clicking.
                landingPageType
                    (string, optional): Preview only. Enum: [ STORE, MOMENT, OFF_AMAZON_LINK ]
                adName
                    (string, optional): Preview only. The name of the ad.
                isMobile
                    (boolean, optional): Preview as if on mobile environment.
                isOnAmazon
                    (boolean, optional): Preview as if on Amazon site (affects AdChoices icon).

        Returns
            ApiResponse
        """
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs)
