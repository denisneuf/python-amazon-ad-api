User invitations
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/user-invitations
    * - **Specification**
      - https://dtrnk0o2zy01c.cloudfront.net/openapi/en-us/dest/AdvertisingInvitations_prod_3p.json
    * - **Class**
      - ``ad_api.api.AdvertisingInvitations``

Manage invitations for advertising accounts.

.. autoclass:: ad_api.api.AdvertisingInvitations
   :noindex:
   :no-members:

.. _advertising-invitations-create-user-invitations-section:

Create User Invitations
-----------------------

.. _advertising-invitations-create-user-invitations:

create_user_invitations
~~~~~~~~~~~~~~~~~~~~~~~

POST /user-invitations -- CreateUserInvitations

Create user invitations for advertising accounts.

.. automethod:: ad_api.api.AdvertisingInvitations.create_user_invitations
   :noindex:

.. _advertising-invitations-update-user-invitations-section:

Update User Invitations
-----------------------

.. _advertising-invitations-update-user-invitations:

update_user_invitations
~~~~~~~~~~~~~~~~~~~~~~~

PUT /user-invitations -- UpdateUserInvitations

Update user invitations (revoke or resend).

.. automethod:: ad_api.api.AdvertisingInvitations.update_user_invitations
   :noindex:

.. _advertising-invitations-list-user-invitations-section:

List User Invitations
---------------------

.. _advertising-invitations-list-user-invitations:

list_user_invitations
~~~~~~~~~~~~~~~~~~~~~

POST /user-invitations/list -- ListUserInvitations

List user invitations for advertising accounts.

.. automethod:: ad_api.api.AdvertisingInvitations.list_user_invitations
   :noindex:

.. _advertising-invitations-redeem-user-invitation-section:

Redeem User Invitation
----------------------

.. _advertising-invitations-redeem-user-invitation:

redeem_user_invitation
~~~~~~~~~~~~~~~~~~~~~~

PUT /user-invitations/redeem -- RedeemUserInvitation

Redeem a user invitation.

.. automethod:: ad_api.api.AdvertisingInvitations.redeem_user_invitation
   :noindex:

.. _advertising-invitations-get-user-invitation-section:

Get User Invitations
--------------------

.. _advertising-invitations-get-user-invitation:

get_user_invitation
~~~~~~~~~~~~~~~~~~~

GET /user-invitations/{invitationId} -- GetUserInvitation

Get a user invitation by ID.

.. automethod:: ad_api.api.AdvertisingInvitations.get_user_invitation
   :noindex:
