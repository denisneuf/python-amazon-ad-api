"""Pre-moderation /preModeration.

Contract: PreModeration 3.0. One route, ``POST``, plain ``application/json`` in
the body and in the answer. There is no vendor media type to build here.

It takes the pieces of an ad, a headline, an image, a landing page, and answers
whether each one passes Amazon policy and, when it does not, which rule it
breaks and which words triggered it.

``adProgram`` and ``locale`` are required. ``locale`` uses a hyphen, such as
``fr-FR`` or ``es-ES``; sending one that does not match the account returns
``200`` with a ``LANGUAGE_UNSUPPORTED`` violation instead of an error.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class PreModeration(Client):
    r"""Pre-moderation - /preModeration

    Documentation: https://advertising.amazon.com/API/docs/en-us/pre-moderation
    """

    @sp_endpoint('/preModeration', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def post_pre_moderation(self, **kwargs) -> ApiResponse:
        r"""
        Pre-moderates the components of an ad and returns the policy violations
        found. Read only.

        Request Body [Required]
            | **adProgram** (str): ``DSP``, ``SPONSORED_BRANDS``,
            |   ``SPONSORED_DISPLAY``, ``SPONSORED_TV``, ``STORES`` and the rest
            |   of the enum the contract publishes.
            | **locale** (str): language of the answer, hyphenated, such as
            |   ``fr-FR``. It also drives the language check of the text.

        Request Body [Optional]
            | Up to ten of each: **textComponents**, **imageComponents**,
            |   **videoComponents**, **asinComponents**, **dateComponents**,
            |   **urlComponents**, **thirdPartyComponents**.
            | **recordId** (str): your own id for the request.
            | **targetLanguage** (str): language the ad is written in.

        Each text component takes ``componentType`` (``BRAND_NAME``,
        ``HEADLINE`` or ``OTHER_TEXT``), ``id`` and ``text``. An image component
        takes ``componentType``, ``id`` and ``url``, and optionally
        ``landingPage``. The ``id`` comes back in the answer, which is how one
        tells which component failed.

        Returns
            ApiResponse with ``preModerationId``, ``adProgram``, ``locale`` and
            one list per component sent. Each entry carries
            ``preModerationStatus`` (``APPROVED`` or ``REJECTED``),
            ``policyViolations``, ``corrections`` and the ``id`` of the
            component. A violation names the rule, a human readable
            ``policyDescription``, its ``type`` and the ``textEvidences``, with
            the offending text and where it sits.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
