:orphan:

Activate aimms Version
======================

.. meta::
   :description: Since aimms PRO 2.47.1, all recent aimms versions are available on the Cloud automatically, so you no longer activate or delete versions by hand.
   :keywords: aimms versions, activate version, aimms Cloud, PRO portal, version management, deprecated page

.. note::
 
    Starting with aimms PRO **2.47.1**, aimms Versions page is removed from the Portal. As from this release all the latest aimms Versions are automatically available on the cloud when publishing or updating an App and thus aimms Versions does not need to be activated on your cloud environment.

As part of every aimms release, aimms Versions (aimms PRO Server packages) will be made available on the aimms Cloud Platform. Each aimms Versions contains:

* an installation-free aimms PRO Client without solvers, which will run the client part of the application on the computer of the end-user, and
* an aimms component with all solvers included, to run the server-side optimization sessions.


aimms Versions
--------------

Through the aimms PRO portal, all users with global administrative privileges and users who are member of the AIMMSPublishers group can activate the aimms Versions for their aimms Cloud Platform. You can use activated aimms Versions to deploy aimms applications that are developed and tested using the corresponding aimms developer releases.

.. image:: images/aimms-version-new.png  
    :align: center
    
Activate aimms Version
----------------------

All released aimms Versions are available here. You can choose which  *AIMMS Version* and *Client Architecture* you want to activate for your aimms Cloud Platform. 

.. image:: images/activate-aimms-version-new.png
    :align: center

All activated aimms versions are available for deployment of end-user applications to all users from all environments.

Deletion
--------

On the aimms Versions section of the aimms PRO Portal, you can also delete aimms Versions that you don't need anymore. In case the version that you want to delete it still in use by one or more apps, an error message will tell you so, and the version is not deleted.

aimms PRO Portal allows you to delete all unused aimms Versions in one go by using :menuselection:`Delete unused AIMMS Version` button. This will check if there are any unused aimms Versions and if so then it will delete all such aimms versions.

.. note::
 
    aimms Cloud Platform supports *aimms Version 4.37 or higher*.

