.. Document meta

:orphan:

.. |antsibull-internal-nbsp| unicode:: 0xA0
    :trim:

.. meta::
  :antsibull-docs: 2.30.0

.. Anchors

.. _ansible_collections.ieisystem.inmanage.edit_dns_module:

.. Anchors: short name for ansible.builtin

.. Title

ieisystem.inmanage.edit_dns module -- Set dns information
+++++++++++++++++++++++++++++++++++++++++++++++++++++++++

.. Collection note

.. note::
    This module is part of the `ieisystem.inmanage collection <https://galaxy.ansible.com/ui/repo/published/ieisystem/inmanage/>`_ (version 5.0.0).

    It is not included in ``ansible-core``.
    To check whether it is installed, run :code:`ansible-galaxy collection list`.

    To install it, use: :code:`ansible\-galaxy collection install ieisystem.inmanage`.
    You need further requirements to be able to use this module,
    see :ref:`Requirements <ansible_collections.ieisystem.inmanage.edit_dns_module_requirements>` for details.

    To use it in a playbook, specify: :code:`ieisystem.inmanage.edit_dns`.

.. version_added

.. rst-class:: ansible-version-added

New in ieisystem.inmanage 1.0.0

.. contents::
   :local:
   :depth: 1

.. Deprecated


Synopsis
--------

.. Description

- Set dns information on ieisystem Server.


.. Aliases


.. Requirements

.. _ansible_collections.ieisystem.inmanage.edit_dns_module_requirements:

Requirements
------------
The below requirements are needed on the host that executes this module.

- Python 3.11+
- inmanage\>=1.4.3






.. Options

Parameters
----------

.. tabularcolumns:: \X{1}{3}\X{2}{3}

.. list-table::
  :width: 100%
  :widths: auto
  :header-rows: 1
  :class: longtable ansible-option-table

  * - Parameter
    - Comments

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-dns_iface"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-dns_iface:

      .. rst-class:: ansible-option-title

      **dns_iface**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-dns_iface" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      DNS Interface, input like 'eth0', 'eth1', 'bond0'.

      Required when :emphasis:`dns\_manual=auto`.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-dns_manual"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-dns_manual:

      .. rst-class:: ansible-option-title

      **dns_manual**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-dns_manual" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      DNS Settings. Select whether the DNS interface will be configured manually or automatically.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"manual"`
      - :ansible-option-choices-entry:`"auto"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-dns_priority"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-dns_priority:

      .. rst-class:: ansible-option-title

      **dns_priority**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-dns_priority" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      IP Priority.

      Required when :emphasis:`dns\_manual=auto`.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"4"`
      - :ansible-option-choices-entry:`"6"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-dns_server1"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-dns_server1:

      .. rst-class:: ansible-option-title

      **dns_server1**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-dns_server1" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      DNS Server1 IPv4 or IPv6 address.

      Required when :emphasis:`dns\_manual=manual`.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-dns_server2"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-dns_server2:

      .. rst-class:: ansible-option-title

      **dns_server2**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-dns_server2" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      DNS Server2 IPv4 or IPv6 address.

      Required when :emphasis:`dns\_manual=manual`.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-dns_server3"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-dns_server3:

      .. rst-class:: ansible-option-title

      **dns_server3**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-dns_server3" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      DNS Server3 IPv4 or IPv6 address.

      Required when :emphasis:`dns\_manual=manual`.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-dns_status"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-dns_status:

      .. rst-class:: ansible-option-title

      **dns_status**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-dns_status" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      DNS status.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"enable"`
      - :ansible-option-choices-entry:`"disable"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-domain_iface"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-domain_iface:

      .. rst-class:: ansible-option-title

      **domain_iface**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-domain_iface" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Network Interface, input like 'eth0\_v4', 'eth0\_v6', 'eth1\_v4', 'eth1\_v6', 'bond0\_v4', 'bond0\_v6'.

      Required when :emphasis:`domain\_manual=auto`.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-domain_manual"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-domain_manual:

      .. rst-class:: ansible-option-title

      **domain_manual**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-domain_manual" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Domain Settings. Select whether the domain interface will be configured manually or automatically.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"manual"`
      - :ansible-option-choices-entry:`"auto"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-domain_name"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-domain_name:

      .. rst-class:: ansible-option-title

      **domain_name**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-domain_name" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Domain Name.

      Required when :emphasis:`domain\_manual=manual`.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-host"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-host:

      .. rst-class:: ansible-option-title

      **host**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-host" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Specifies the DNS host name or address for connecting to the remote device over the specified transport. The value of host is used as the destination address for the transport.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-host_cfg"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-host_cfg:

      .. rst-class:: ansible-option-title

      **host_cfg**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-host_cfg" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Host Settings. Select whether the host name will be configured manually or automatically.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"manual"`
      - :ansible-option-choices-entry:`"auto"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-host_name"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-host_name:

      .. rst-class:: ansible-option-title

      **host_name**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-host_name" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Host Name.

      Required when :emphasis:`host\_cfg=manual`.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-password"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-password:

      .. rst-class:: ansible-option-title

      **password**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-password" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Specifies the password to use to authenticate the connection to the remote device. If the value is not specified in the task, the value of environment variable :literal:`ANSIBLE\_NET\_PASSWORD` will be used instead.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-provider"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-provider:

      .. rst-class:: ansible-option-title

      **provider**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-provider" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`dictionary`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      A dict object containing connection details.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-indent"></div><div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-provider/host"></div>

      .. raw:: latex

        \hspace{0.02\textwidth}\begin{minipage}[t]{0.3\textwidth}

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-provider/host:

      .. rst-class:: ansible-option-title

      **host**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-provider/host" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

      .. raw:: latex

        \end{minipage}

    - .. raw:: html

        <div class="ansible-option-indent-desc"></div><div class="ansible-option-cell">

      Specifies the DNS host name or address for connecting to the remote device over the specified transport. The value of host is used as the destination address for the transport.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-indent"></div><div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-provider/password"></div>

      .. raw:: latex

        \hspace{0.02\textwidth}\begin{minipage}[t]{0.3\textwidth}

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-provider/password:

      .. rst-class:: ansible-option-title

      **password**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-provider/password" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

      .. raw:: latex

        \end{minipage}

    - .. raw:: html

        <div class="ansible-option-indent-desc"></div><div class="ansible-option-cell">

      Specifies the password to use to authenticate the connection to the remote device. If the value is not specified in the task, the value of environment variable :literal:`ANSIBLE\_NET\_PASSWORD` will be used instead.


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-indent"></div><div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-provider/username"></div>

      .. raw:: latex

        \hspace{0.02\textwidth}\begin{minipage}[t]{0.3\textwidth}

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-provider/username:

      .. rst-class:: ansible-option-title

      **username**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-provider/username" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

      .. raw:: latex

        \end{minipage}

    - .. raw:: html

        <div class="ansible-option-indent-desc"></div><div class="ansible-option-cell">

      Configures the username to use to authenticate the connection to the remote device. If the value is not specified in the task, the value of environment variable :literal:`ANSIBLE\_NET\_USERNAME` will be used instead.


      .. raw:: html

        </div>


  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-register_status1"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-register_status1:

      .. rst-class:: ansible-option-title

      **register_status1**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-register_status1" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      BMC register status 1.

      Only the M6 model supports this parameter.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"enable"`
      - :ansible-option-choices-entry:`"disable"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-register_status2"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-register_status2:

      .. rst-class:: ansible-option-title

      **register_status2**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-register_status2" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      BMC register status 2.

      Only the M6 model supports this parameter.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"enable"`
      - :ansible-option-choices-entry:`"disable"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-registration_method1"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-registration_method1:

      .. rst-class:: ansible-option-title

      **registration_method1**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-registration_method1" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Registration method 1.

      Only the M6 model supports this parameter.

      Required when :emphasis:`register\_status1=enable`.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"nsupdate"`
      - :ansible-option-choices-entry:`"dhcp"`
      - :ansible-option-choices-entry:`"hostname"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-registration_method2"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-registration_method2:

      .. rst-class:: ansible-option-title

      **registration_method2**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-registration_method2" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Registration method 2.

      Only the M6 model supports this parameter.

      Required when :emphasis:`register\_status2=enable`.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"nsupdate"`
      - :ansible-option-choices-entry:`"dhcp"`
      - :ansible-option-choices-entry:`"hostname"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-username"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__parameter-username:

      .. rst-class:: ansible-option-title

      **username**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-username" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Configures the username to use to authenticate the connection to the remote device. If the value is not specified in the task, the value of environment variable :literal:`ANSIBLE\_NET\_USERNAME` will be used instead.


      .. raw:: html

        </div>


.. Attributes


Attributes
----------

.. tabularcolumns:: \X{2}{10}\X{3}{10}\X{5}{10}

.. list-table::
  :width: 100%
  :widths: auto
  :header-rows: 1
  :class: longtable ansible-option-table

  * - Attribute
    - Support
    - Description

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="attribute-check_mode"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__attribute-check_mode:

      .. rst-class:: ansible-option-title

      **check_mode**

      .. raw:: html

        <a class="ansibleOptionLink" href="#attribute-check_mode" title="Permalink to this attribute"></a>

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      :ansible-attribute-support-label:`Support: \ `\ :ansible-attribute-support-none:`none`


      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Does not support check\_mode.


      .. raw:: html

        </div>



.. Notes


.. Seealso


.. Examples

Examples
--------

.. code-block:: yaml+jinja

    - name: DNS test
      hosts: inmanage
      connection: local
      gather_facts: false
      vars:
        inmanage:
          host: "{{ ansible_ssh_host }}"
          username: "{{ username }}"
          password: "{{ password }}"

      tasks:

      - name: "Set dns information"
        ieisystem.inmanage.edit_dns:
          dns_status: "disable"
          provider: "{{ inmanage }}"

      - name: "Set dns information"
        ieisystem.inmanage.edit_dns:
          dns_status: "enable"
          host_cfg: "manual"
          host_name: "123456789"
          domain_manual: "auto"
          domain_iface: "eth0_v4"
          dns_manual: "manual"
          dns_server1: "100.2.2.2"
          dns_server2: "100.2.2.3"
          dns_server3: "100.2.2.4"
          provider: "{{ inmanage }}"

      - name: "Set dns information"
        ieisystem.inmanage.edit_dns:
          dns_status: "enable"
          host_cfg: "manual"
          host_name: "123456789"
          domain_manual: "manual"
          domain_name: "test.com"
          dns_manual: "auto"
          dns_iface: "eth0"
          dns_priority: "4"
          provider: "{{ inmanage }}"



.. Facts


.. Return values

Return Values
-------------
Common return values are documented :ref:`here <common_return_values>`, the following are the fields unique to this module:

.. tabularcolumns:: \X{1}{3}\X{2}{3}

.. list-table::
  :width: 100%
  :widths: auto
  :header-rows: 1
  :class: longtable ansible-option-table

  * - Key
    - Description

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="return-changed"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__return-changed:

      .. rst-class:: ansible-option-title

      **changed**

      .. raw:: html

        <a class="ansibleOptionLink" href="#return-changed" title="Permalink to this return value"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`boolean`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Check to see if a change was made on the device.


      .. rst-class:: ansible-option-line

      :ansible-option-returned-bold:`Returned:` always


      .. raw:: html

        </div>


  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="return-message"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__return-message:

      .. rst-class:: ansible-option-title

      **message**

      .. raw:: html

        <a class="ansibleOptionLink" href="#return-message" title="Permalink to this return value"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`any`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Messages returned after module execution (string or list of strings).


      .. rst-class:: ansible-option-line

      :ansible-option-returned-bold:`Returned:` always


      .. raw:: html

        </div>


  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="return-state"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_dns_module__return-state:

      .. rst-class:: ansible-option-title

      **state**

      .. raw:: html

        <a class="ansibleOptionLink" href="#return-state" title="Permalink to this return value"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Status after module execution.


      .. rst-class:: ansible-option-line

      :ansible-option-returned-bold:`Returned:` always


      .. raw:: html

        </div>



..  Status (Presently only deprecated)


.. Authors

Authors
~~~~~~~

- WangBaoshan (@ieisystem)


.. Extra links

Collection links
~~~~~~~~~~~~~~~~

.. ansible-links::

  - title: "Issue Tracker"
    url: "https://github.com/ieisystem/ieisystem.inmanage/issues"
    external: true
  - title: "Repository (Sources)"
    url: "https://github.com/ieisystem/ieisystem.inmanage"
    external: true


.. Parsing errors
