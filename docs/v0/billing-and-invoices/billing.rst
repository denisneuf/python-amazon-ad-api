Billing
=======

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/billing
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdvertisingBilling_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdvertisingBilling_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.billing.Billing``

Billing operations.

.. autoclass:: ad_api.api.billing.Billing
   :noindex:
   :no-members:

.. _billing-billing-documents:

Billing Documents
-----------------

.. _billing-get-billing-document:

get_billing_document
~~~~~~~~~~~~~~~~~~~~

GET /billing/documents/{documentId} -- GetDocument

.. automethod:: ad_api.api.billing.Billing.get_billing_document
   :noindex:

.. _billing-pay-invoices-section:

Pay Invoices
------------

.. _billing-pay-invoices:

pay_invoices
~~~~~~~~~~~~

POST /billing/invoices/pay -- PayInvoices

.. automethod:: ad_api.api.billing.Billing.pay_invoices
   :noindex:

.. _billing-notifications:

Billing Notifications
---------------------

.. _billing-list-billing-notifications:

list_billing_notifications
~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /billing/notifications -- bulkGetBillingNotifications

.. automethod:: ad_api.api.billing.Billing.list_billing_notifications
   :noindex:

.. _billing-create-payment-agreement:

Create Payment Agreement
------------------------

.. _billing-create-payment-agreements:

create_payment_agreements
~~~~~~~~~~~~~~~~~~~~~~~~~

POST /billing/paymentAgreements -- CreatePaymentAgreements

.. automethod:: ad_api.api.billing.Billing.create_payment_agreements
   :noindex:

.. _billing-get-payment-agreements-section:

Get Payment Agreements
----------------------

.. _billing-get-payment-agreements:

get_payment_agreements
~~~~~~~~~~~~~~~~~~~~~~

POST /billing/paymentAgreements/list -- GetPaymentAgreements

.. automethod:: ad_api.api.billing.Billing.get_payment_agreements
   :noindex:

.. _billing-get-payment-methods:

Get Payment Methods
-------------------

.. _billing-get-customer-payment-methods:

get_customer_payment_methods
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /billing/paymentMethods/list -- GetCustomerPaymentMethods

.. automethod:: ad_api.api.billing.Billing.get_customer_payment_methods
   :noindex:

.. _billing-create-payment-profiles-section:

Create Payment Profiles
-----------------------

.. _billing-create-payment-profiles:

create_payment_profiles
~~~~~~~~~~~~~~~~~~~~~~~

POST /billing/paymentProfiles -- CreatePaymentProfiles

.. automethod:: ad_api.api.billing.Billing.create_payment_profiles
   :noindex:

.. _billing-status:

Billing Status
--------------

.. _billing-list-billing-status:

list_billing_status
~~~~~~~~~~~~~~~~~~~

POST /billing/statuses -- bulkGetBillingStatus

.. automethod:: ad_api.api.billing.Billing.list_billing_status
   :noindex:

.. _billing-profiles:

Billing Profiles
----------------

.. _billing-get-billing-profile-agreement-content:

get_billing_profile_agreement_content
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /billingProfileAgreementContents/{billingProfileAgreementContentId} -- GetBillingProfileAgreementContent

.. automethod:: ad_api.api.billing.Billing.get_billing_profile_agreement_content
   :noindex:

.. _billing-apply-billing-profile:

apply_billing_profile
~~~~~~~~~~~~~~~~~~~~~

POST /billingProfileUsages -- ApplyBillingProfile

.. automethod:: ad_api.api.billing.Billing.apply_billing_profile
   :noindex:

.. _billing-list-billing-profile-usages:

list_billing_profile_usages
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /billingProfileUsages/list -- GetBillingProfileUsages

.. automethod:: ad_api.api.billing.Billing.list_billing_profile_usages
   :noindex:

.. _billing-create-billing-profiles:

create_billing_profiles
~~~~~~~~~~~~~~~~~~~~~~~

POST /billingProfiles -- CreateBillingProfiles

.. automethod:: ad_api.api.billing.Billing.create_billing_profiles
   :noindex:

.. _billing-update-billing-profiles:

update_billing_profiles
~~~~~~~~~~~~~~~~~~~~~~~

PUT /billingProfiles -- UpdateBillingProfiles

.. automethod:: ad_api.api.billing.Billing.update_billing_profiles
   :noindex:

.. _billing-list-billing-profiles:

list_billing_profiles
~~~~~~~~~~~~~~~~~~~~~

POST /billingProfiles/list -- GetBillingProfiles

.. automethod:: ad_api.api.billing.Billing.list_billing_profiles
   :noindex:

.. _billing-statements:

Billing Statements
------------------

.. _billing-create-billing-statement:

create_billing_statement
~~~~~~~~~~~~~~~~~~~~~~~~

POST /billingStatements -- CreateBillingStatement

.. automethod:: ad_api.api.billing.Billing.create_billing_statement
   :noindex:

.. _billing-get-billing-statement:

get_billing_statement
~~~~~~~~~~~~~~~~~~~~~

GET /billingStatements/{billingStatementRequestId} -- GetBillingStatement

.. automethod:: ad_api.api.billing.Billing.get_billing_statement
   :noindex:

.. _billing-invoice-summary:

Billing Invoice Summary(s)
--------------------------

.. _billing-invoice-summaries:

invoice_summaries
~~~~~~~~~~~~~~~~~

POST /invoiceSummaries/list -- GetBillingInvoiceSummaries

.. automethod:: ad_api.api.billing.Billing.invoice_summaries
   :noindex:

.. _billing-invoice:

invoice
-------

.. _billing-list-invoices:

list_invoices
~~~~~~~~~~~~~

GET /invoices -- getAdvertiserInvoices

.. automethod:: ad_api.api.billing.Billing.list_invoices
   :noindex:

.. _billing-get-invoice:

get_invoice
~~~~~~~~~~~

GET /invoices/{invoiceId} -- getInvoice

.. automethod:: ad_api.api.billing.Billing.get_invoice
   :noindex:
