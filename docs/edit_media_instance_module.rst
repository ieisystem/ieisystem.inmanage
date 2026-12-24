.. Document meta

:orphan:

.. |antsibull-internal-nbsp| unicode:: 0xA0
    :trim:

.. meta::
  :antsibull-docs: 2.30.0

.. Anchors

.. _ansible_collections.ieisystem.inmanage.edit_media_instance_module:

.. Anchors: short name for ansible.builtin

.. Title

ieisystem.inmanage.edit_media_instance module -- Set Virtual Media Instance
+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

.. Collection note

.. note::
    This module is part of the `ieisystem.inmanage collection <https://galaxy.ansible.com/ui/repo/published/ieisystem/inmanage/>`_ (version 5.0.0).

    It is not included in ``ansible-core``.
    To check whether it is installed, run :code:`ansible-galaxy collection list`.

    To install it, use: :code:`ansible\-galaxy collection install ieisystem.inmanage`.
    You need further requirements to be able to use this module,
    see :ref:`Requirements <ansible_collections.ieisystem.inmanage.edit_media_instance_module_requirements>` for details.

    To use it in a playbook, specify: :code:`ieisystem.inmanage.edit_media_instance`.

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

- Set Virtual Media Instance on ieisystem Server.


.. Aliases


.. Requirements

.. _ansible_collections.ieisystem.inmanage.edit_media_instance_module_requirements:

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
        <div class="ansibleOptionAnchor" id="parameter-host"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-host:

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
        <div class="ansibleOptionAnchor" id="parameter-kvm_num_cd"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-kvm_num_cd:

      .. rst-class:: ansible-option-title

      **kvm_num_cd**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-kvm_num_cd" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`integer`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Select the number of Remote KVM CD/DVD devices that support for virtual Media redirection.

      The max support number of html5 KVM is 2 and java KVM is 4.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`0`
      - :ansible-option-choices-entry:`1`
      - :ansible-option-choices-entry:`2`
      - :ansible-option-choices-entry:`3`
      - :ansible-option-choices-entry:`4`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-kvm_num_fd"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-kvm_num_fd:

      .. rst-class:: ansible-option-title

      **kvm_num_fd**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-kvm_num_fd" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`integer`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Select the number of Remote KVM floppy devices that support for Virtual Media redirection.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`0`
      - :ansible-option-choices-entry:`1`
      - :ansible-option-choices-entry:`2`
      - :ansible-option-choices-entry:`3`
      - :ansible-option-choices-entry:`4`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-kvm_num_hd"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-kvm_num_hd:

      .. rst-class:: ansible-option-title

      **kvm_num_hd**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-kvm_num_hd" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`integer`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Select the number of Remote KVM Hard disk devices to support for Virtual Media redirection.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`0`
      - :ansible-option-choices-entry:`1`
      - :ansible-option-choices-entry:`2`
      - :ansible-option-choices-entry:`3`
      - :ansible-option-choices-entry:`4`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-num_cd"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-num_cd:

      .. rst-class:: ansible-option-title

      **num_cd**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-num_cd" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`integer`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Select the number of CD/DVD devices that support for Virtual Media redirection.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`0`
      - :ansible-option-choices-entry:`1`
      - :ansible-option-choices-entry:`2`
      - :ansible-option-choices-entry:`3`
      - :ansible-option-choices-entry:`4`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-num_fd"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-num_fd:

      .. rst-class:: ansible-option-title

      **num_fd**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-num_fd" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`integer`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Select the number of floppy devices that support for Virtual Media redirection.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`0`
      - :ansible-option-choices-entry:`1`
      - :ansible-option-choices-entry:`2`
      - :ansible-option-choices-entry:`3`
      - :ansible-option-choices-entry:`4`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-num_hd"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-num_hd:

      .. rst-class:: ansible-option-title

      **num_hd**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-num_hd" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`integer`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Select the number of harddisk devices that support for Virtual Media redirection.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`0`
      - :ansible-option-choices-entry:`1`
      - :ansible-option-choices-entry:`2`
      - :ansible-option-choices-entry:`3`
      - :ansible-option-choices-entry:`4`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-password"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-password:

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
        <div class="ansibleOptionAnchor" id="parameter-power_save_mode"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-power_save_mode:

      .. rst-class:: ansible-option-title

      **power_save_mode**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-power_save_mode" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Check this option to enable Power Save Mode in BMC.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"Enable"`
      - :ansible-option-choices-entry:`"Disable"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-provider"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-provider:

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

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-provider/host:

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

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-provider/password:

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

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-provider/username:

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
        <div class="ansibleOptionAnchor" id="parameter-sd_media"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-sd_media:

      .. rst-class:: ansible-option-title

      **sd_media**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-sd_media" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Check this option to enable SD Media support in BMC.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"Enable"`
      - :ansible-option-choices-entry:`"Disable"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-secure_channel"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-secure_channel:

      .. rst-class:: ansible-option-title

      **secure_channel**

      .. raw:: html

        <a class="ansibleOptionLink" href="#parameter-secure_channel" title="Permalink to this option"></a>

      .. ansible-option-type-line::

        :ansible-option-type:`string`

      .. raw:: html

        </div>

    - .. raw:: html

        <div class="ansible-option-cell">

      Check this option to enable encrypt media recirection packets.

      Only the M5/M6 model supports this parameter.


      .. rst-class:: ansible-option-line

      :ansible-option-choices:`Choices:`

      - :ansible-option-choices-entry:`"Enable"`
      - :ansible-option-choices-entry:`"Disable"`


      .. raw:: html

        </div>

  * - .. raw:: html

        <div class="ansible-option-cell">
        <div class="ansibleOptionAnchor" id="parameter-username"></div>

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__parameter-username:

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

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__attribute-check_mode:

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

    - name: Media instance test
      hosts: inmanage
      connection: local
      gather_facts: false
      vars:
        inmanage:
          host: "{{ ansible_ssh_host }}"
          username: "{{ username }}"
          password: "{{ password }}"

      tasks:

      - name: "Set media instance"
        ieisystem.inmanage.edit_media_instance:
          num_fd: 1
          num_cd: 1
          num_hd: 1
          kvm_num_fd: 1
          kvm_num_cd: 1
          kvm_num_hd: 1
          sd_media: "Enable"
          secure_channel: "Enable"
          power_save_mode: "Enable"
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

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__return-changed:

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

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__return-message:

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

      .. _ansible_collections.ieisystem.inmanage.edit_media_instance_module__return-state:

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
