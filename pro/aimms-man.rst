aimms Version Management
========================

.. meta::
   :description: Install and manage the aimms versions that an on-premise aimms PRO server uses to run apps, and remove versions you no longer need.
   :keywords: aimms versions, version management, aimms PRO, on-premise, install version

.. note::

    This section of the aimms PRO documentation does *not* apply to the :doc:`aimms Cloud Platform </cloud/index>`. See :doc:`here </cloud/activation>` for aimms Cloud Platform specific instructions for activating aimms versions.

As part of every aimms release, so-called aimms PRO Server packages will be made available. Through the aimms PRO portal, all users with global administrative privileges and users who are member of the AIMMSPublishers group can publish aimms PRO Server packages to aimms PRO. You can use published aimms PRO Server packages to deploy aimms applications that are developed and tested using the corresponding aimms developer releases. Each aimms PRO Server package contains:

* an installation-free aimms PRO Client without solvers, which will run the client part of the application on the computer of the end-user, and
* an aimms component with all solvers included, to run the server-side optimization sessions.


All published aimms versions are available for deployment of end-user applications to all users from all environments.

.. topic:: How to publish a new aimms version on PRO on premise?

    #. Go to the aimms download page https://aimms.com/english/developers/downloads/download-aimms/
    #. In the application column, choose "PRO package", and the relevant settings for your PRO platform. Click on the URL link, and download the aimms PRO Package.
    #. In your PRO platform, go to the menu tab "AIMMS Version" and click on "Publish AIMMS Version"
    #. Browse to your just downloaded aimms PRO Package.
    #. You should see the new aimms version published when getting back to the "AIMMS Versions" menu tab
    
.. note::

    On aimms Cloud, you only need to "Activate" a new aimms version, going to the aimms Versions menu tab. See also :doc:`here </cloud/activation>` for more details.

Deletion
--------

On the aimms Versions section of the PRO Portal, you can also delete aimms PRO Server packages that you don't need anymore. In case the version that you want to delete it still in use by one or more apps, an error message will tell you so, and the version is not deleted.

Starting from PRO 2.16, Portal allows you to delete all unused aimms Versions in one go by using :menuselection:`Delete unused AIMMS Version` button. This will check if there are any unused aimms Versions and if so then it will delete all such aimms versions.
