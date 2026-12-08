Installation of aimms PRO on Windows
====================================

.. meta::
   :description: Install aimms PRO on Windows after the license server: run the installer, choose where data is stored and see the default ports used.
   :keywords: aimms PRO, installation, Windows, installer, data location, default ports

Now that you have installed the aimms Network License Server and set up the required licenses and profiles, you can install aimms PRO 2.0. The installer will install three Windows services:

* aimms PRO 2.0 Portal Service
* PRO 2.0 Service
* aimms PRO Postgresql-x64-9.3

The aimms PRO services are configured to start automatically. The aimms PRO 2.0 Portal Service will fail to start if the aimms PRO 2.0 Service is not already running. Depending on the host performance, a minimum of 30 seconds is required for the aimms PRO 2.0 Service to start.

Database Support
----------------

aimms PRO 2.0 stores all of its data in a database. The database used is PostgreSQL. In order to ensure the optimal performance of aimms PRO 2.0, the database should be in the same data center as the aimms PRO installation. The PostgreSQL administration application (called ``pgAdmin``) can be found in ``installDir/pgsql/bin/pgAdmin3.exe``.

Installation and Data Location
------------------------------

As part of the installation of aimms PRO, you can select the locations where the executable files will be installed (from now on referred to as *installDir*), as well as the location where aimms PRO will store its configuration files and runtime data (from now on referred to as ``dataDir``). The default installation location is:

.. code-block:: none
    
    C:/Program Files/AimmsPRO 2.0
    
whereas the default data location is:

.. code-block:: none

    C:/ProgramData/AimmsPRO 2.0

Default Ports
-------------

By default, the aimms PRO service is configured to listen on TCP port 19340, whereas the aimms PRO Portal service will listen on port 8080 over HTTP. You can modify these settings, configure SSL for PRO communications and HTTPS access to the portal using the `aimms PRO Configurator <#using-the-aimms-pro-configurator>`_ tool, which is automatically installed for you when installing aimms PRO 2.0.

