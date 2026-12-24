.. meta::
  :antsibull-docs: 2.30.0


.. _plugins_in_ieisystem.inmanage:

Ieisystem.Inmanage
==================

Collection version 5.0.0

.. contents::
   :local:
   :depth: 1

Description
-----------

ieisystem Server supports ansible management device.

**Author:**

* InManage OSS <inmanage.oss@ieisystem.com>

**Supported ansible-core versions:**

* 2.18 or newer

.. ansible-links::

  - title: "Issue Tracker"
    url: "https://github.com/ieisystem/ieisystem.inmanage/issues"
    external: true
  - title: "Repository (Sources)"
    url: "https://github.com/ieisystem/ieisystem.inmanage"
    external: true




.. toctree::
    :maxdepth: 1

.. _plugin_index_for_ieisystem.inmanage:

Plugin Index
------------

These are the plugins in the ieisystem.inmanage collection:

.. _module_plugins_in_ieisystem.inmanage:

Modules
~~~~~~~

* :ansplugin:`ad_group module <ieisystem.inmanage.ad_group#module>` -- Manage active directory group information
* :ansplugin:`ad_group_info module <ieisystem.inmanage.ad_group_info#module>` -- Get active directory group information
* :ansplugin:`ad_info module <ieisystem.inmanage.ad_info#module>` -- Get active directory information
* :ansplugin:`adapter_info module <ieisystem.inmanage.adapter_info#module>` -- Get adapter information
* :ansplugin:`add_ldisk module <ieisystem.inmanage.add_ldisk#module>` -- Create logical disk
* :ansplugin:`alert_policy_info module <ieisystem.inmanage.alert_policy_info#module>` -- Get alert policy
* :ansplugin:`audit_log_info module <ieisystem.inmanage.audit_log_info#module>` -- Get BMC audit log information
* :ansplugin:`auto_capture_info module <ieisystem.inmanage.auto_capture_info#module>` -- Get auto capture screen information
* :ansplugin:`backplane_info module <ieisystem.inmanage.backplane_info#module>` -- Get disk backplane information
* :ansplugin:`backup module <ieisystem.inmanage.backup#module>` -- Backup server settings
* :ansplugin:`bios_export module <ieisystem.inmanage.bios_export#module>` -- Export BIOS config
* :ansplugin:`bios_import module <ieisystem.inmanage.bios_import#module>` -- Import BIOS config
* :ansplugin:`bios_info module <ieisystem.inmanage.bios_info#module>` -- Get BIOS setup
* :ansplugin:`bmc_info module <ieisystem.inmanage.bmc_info#module>` -- Get BMC information
* :ansplugin:`boot_image_info module <ieisystem.inmanage.boot_image_info#module>` -- Get bmc boot image information
* :ansplugin:`boot_option_info module <ieisystem.inmanage.boot_option_info#module>` -- Get BIOS boot options
* :ansplugin:`clear_audit_log module <ieisystem.inmanage.clear_audit_log#module>` -- Clear BMC audit log
* :ansplugin:`clear_event_log module <ieisystem.inmanage.clear_event_log#module>` -- Clear event log
* :ansplugin:`clear_system_log module <ieisystem.inmanage.clear_system_log#module>` -- Clear BMC system log
* :ansplugin:`collect_blackbox module <ieisystem.inmanage.collect_blackbox#module>` -- Collect blackbox log
* :ansplugin:`collect_log module <ieisystem.inmanage.collect_log#module>` -- Collect logs
* :ansplugin:`connect_media_info module <ieisystem.inmanage.connect_media_info#module>` -- Get remote images redirection information
* :ansplugin:`cpu_info module <ieisystem.inmanage.cpu_info#module>` -- Get CPU information
* :ansplugin:`del_session module <ieisystem.inmanage.del_session#module>` -- Delete session
* :ansplugin:`dns_info module <ieisystem.inmanage.dns_info#module>` -- Get dns information
* :ansplugin:`download_auto_screenshot module <ieisystem.inmanage.download_auto_screenshot#module>` -- Download auto screenshots
* :ansplugin:`download_manual_screenshot module <ieisystem.inmanage.download_manual_screenshot#module>` -- Download manual screenshots
* :ansplugin:`edit_ad module <ieisystem.inmanage.edit_ad#module>` -- Set active directory information
* :ansplugin:`edit_alert_policy module <ieisystem.inmanage.edit_alert_policy#module>` -- Set alert policy
* :ansplugin:`edit_auto_capture module <ieisystem.inmanage.edit_auto_capture#module>` -- Set auto capture screen
* :ansplugin:`edit_bios module <ieisystem.inmanage.edit_bios#module>` -- Set BIOS setup attributes
* :ansplugin:`edit_boot_image module <ieisystem.inmanage.edit_boot_image#module>` -- Set bmc boot image
* :ansplugin:`edit_boot_option module <ieisystem.inmanage.edit_boot_option#module>` -- Set BIOS boot options
* :ansplugin:`edit_connect_media module <ieisystem.inmanage.edit_connect_media#module>` -- Start/Stop virtual media Image
* :ansplugin:`edit_dns module <ieisystem.inmanage.edit_dns#module>` -- Set dns information
* :ansplugin:`edit_event_log_policy module <ieisystem.inmanage.edit_event_log_policy#module>` -- Set event log policy
* :ansplugin:`edit_fan module <ieisystem.inmanage.edit_fan#module>` -- Set fan information
* :ansplugin:`edit_fru module <ieisystem.inmanage.edit_fru#module>` -- Set fru settings
* :ansplugin:`edit_ipv4 module <ieisystem.inmanage.edit_ipv4#module>` -- Set ipv4 information
* :ansplugin:`edit_ipv6 module <ieisystem.inmanage.edit_ipv6#module>` -- Set ipv6 information
* :ansplugin:`edit_kvm module <ieisystem.inmanage.edit_kvm#module>` -- Set KVM
* :ansplugin:`edit_ldap module <ieisystem.inmanage.edit_ldap#module>` -- Set ldap information
* :ansplugin:`edit_ldisk module <ieisystem.inmanage.edit_ldisk#module>` -- Set logical disk
* :ansplugin:`edit_log_setting module <ieisystem.inmanage.edit_log_setting#module>` -- Set bmc system and audit log setting
* :ansplugin:`edit_m6_log_setting module <ieisystem.inmanage.edit_m6_log_setting#module>` -- Set bmc system and audit log setting
* :ansplugin:`edit_manual_capture module <ieisystem.inmanage.edit_manual_capture#module>` -- Set manual capture screen
* :ansplugin:`edit_media_instance module <ieisystem.inmanage.edit_media_instance#module>` -- Set Virtual Media Instance
* :ansplugin:`edit_ncsi module <ieisystem.inmanage.edit_ncsi#module>` -- Set ncsi information
* :ansplugin:`edit_network module <ieisystem.inmanage.edit_network#module>` -- Set network information
* :ansplugin:`edit_network_bond module <ieisystem.inmanage.edit_network_bond#module>` -- Set network bond
* :ansplugin:`edit_network_link module <ieisystem.inmanage.edit_network_link#module>` -- Set network link
* :ansplugin:`edit_ntp module <ieisystem.inmanage.edit_ntp#module>` -- Set NTP
* :ansplugin:`edit_pdisk module <ieisystem.inmanage.edit_pdisk#module>` -- Set physical disk
* :ansplugin:`edit_power_budget module <ieisystem.inmanage.edit_power_budget#module>` -- Set power budget information
* :ansplugin:`edit_power_restore module <ieisystem.inmanage.edit_power_restore#module>` -- Set power restore information
* :ansplugin:`edit_power_status module <ieisystem.inmanage.edit_power_status#module>` -- Set power status information
* :ansplugin:`edit_preserve_config module <ieisystem.inmanage.edit_preserve_config#module>` -- Set preserve config
* :ansplugin:`edit_psu_config module <ieisystem.inmanage.edit_psu_config#module>` -- Set psu config information
* :ansplugin:`edit_psu_peak module <ieisystem.inmanage.edit_psu_peak#module>` -- Set psu peak information
* :ansplugin:`edit_restore_factory_default module <ieisystem.inmanage.edit_restore_factory_default#module>` -- Set preserver config
* :ansplugin:`edit_service module <ieisystem.inmanage.edit_service#module>` -- Set service settings
* :ansplugin:`edit_smtp module <ieisystem.inmanage.edit_smtp#module>` -- Set SMTP information
* :ansplugin:`edit_smtp_com module <ieisystem.inmanage.edit_smtp_com#module>` -- Set SMTP information
* :ansplugin:`edit_smtp_dest module <ieisystem.inmanage.edit_smtp_dest#module>` -- Set SMTP information
* :ansplugin:`edit_snmp module <ieisystem.inmanage.edit_snmp#module>` -- Set snmp
* :ansplugin:`edit_snmp_trap module <ieisystem.inmanage.edit_snmp_trap#module>` -- Set snmp trap
* :ansplugin:`edit_system_lock_mode module <ieisystem.inmanage.edit_system_lock_mode#module>` -- Set system lock mode information
* :ansplugin:`edit_threshold module <ieisystem.inmanage.edit_threshold#module>` -- Set threshold information
* :ansplugin:`edit_uid module <ieisystem.inmanage.edit_uid#module>` -- Set UID
* :ansplugin:`edit_virtual_media module <ieisystem.inmanage.edit_virtual_media#module>` -- Set virtual media
* :ansplugin:`edit_vlan module <ieisystem.inmanage.edit_vlan#module>` -- Set vlan information
* :ansplugin:`event_log_info module <ieisystem.inmanage.event_log_info#module>` -- Get event log information
* :ansplugin:`event_log_policy_info module <ieisystem.inmanage.event_log_policy_info#module>` -- Get event log policy information
* :ansplugin:`fan_info module <ieisystem.inmanage.fan_info#module>` -- Get fan information
* :ansplugin:`fru_info module <ieisystem.inmanage.fru_info#module>` -- Get fru information
* :ansplugin:`fw_version_info module <ieisystem.inmanage.fw_version_info#module>` -- Get firmware version information
* :ansplugin:`generate_ssl module <ieisystem.inmanage.generate_ssl#module>` -- Generate SSL certificate
* :ansplugin:`gpu_info module <ieisystem.inmanage.gpu_info#module>` -- Get GPU information
* :ansplugin:`hard_disk_info module <ieisystem.inmanage.hard_disk_info#module>` -- Get hard disk information
* :ansplugin:`hba_info module <ieisystem.inmanage.hba_info#module>` -- Get HBA information
* :ansplugin:`kvm_info module <ieisystem.inmanage.kvm_info#module>` -- Get KVM information
* :ansplugin:`ldap_group module <ieisystem.inmanage.ldap_group#module>` -- Manage ldap group information
* :ansplugin:`ldap_group_info module <ieisystem.inmanage.ldap_group_info#module>` -- Get ldap group information
* :ansplugin:`ldap_info module <ieisystem.inmanage.ldap_info#module>` -- Get ldap information
* :ansplugin:`ldisk_info module <ieisystem.inmanage.ldisk_info#module>` -- Get logical disks information
* :ansplugin:`log_setting_info module <ieisystem.inmanage.log_setting_info#module>` -- Get bmc log setting information
* :ansplugin:`media_instance_info module <ieisystem.inmanage.media_instance_info#module>` -- Get Virtual Media Instance information
* :ansplugin:`mem_info module <ieisystem.inmanage.mem_info#module>` -- Get memory information
* :ansplugin:`ncsi_info module <ieisystem.inmanage.ncsi_info#module>` -- Get ncsi information
* :ansplugin:`network_bond_info module <ieisystem.inmanage.network_bond_info#module>` -- Get network bond information
* :ansplugin:`network_info module <ieisystem.inmanage.network_info#module>` -- Get network information
* :ansplugin:`network_link_info module <ieisystem.inmanage.network_link_info#module>` -- Get network link information
* :ansplugin:`ntp_info module <ieisystem.inmanage.ntp_info#module>` -- Get NTP information
* :ansplugin:`onboard_disk_info module <ieisystem.inmanage.onboard_disk_info#module>` -- Get onboard disks information
* :ansplugin:`pcie_info module <ieisystem.inmanage.pcie_info#module>` -- Get PCIE information
* :ansplugin:`pdisk_info module <ieisystem.inmanage.pdisk_info#module>` -- Get physical disks information
* :ansplugin:`power_budget_info module <ieisystem.inmanage.power_budget_info#module>` -- Get power budget information
* :ansplugin:`power_consumption_info module <ieisystem.inmanage.power_consumption_info#module>` -- Get power consumption information
* :ansplugin:`power_restore_info module <ieisystem.inmanage.power_restore_info#module>` -- Get power restore information
* :ansplugin:`power_status_info module <ieisystem.inmanage.power_status_info#module>` -- Get power status information
* :ansplugin:`preserve_config_info module <ieisystem.inmanage.preserve_config_info#module>` -- Get preserve config information
* :ansplugin:`psu_config_info module <ieisystem.inmanage.psu_config_info#module>` -- Get psu config information
* :ansplugin:`psu_info module <ieisystem.inmanage.psu_info#module>` -- Get psu information
* :ansplugin:`psu_peak_info module <ieisystem.inmanage.psu_peak_info#module>` -- Get psu peak information
* :ansplugin:`raid_info module <ieisystem.inmanage.raid_info#module>` -- Get RAID/HBA card and controller information
* :ansplugin:`reset_bmc module <ieisystem.inmanage.reset_bmc#module>` -- BMC reset
* :ansplugin:`reset_kvm module <ieisystem.inmanage.reset_kvm#module>` -- KVM reset
* :ansplugin:`restore module <ieisystem.inmanage.restore#module>` -- Restore server settings
* :ansplugin:`self_test_info module <ieisystem.inmanage.self_test_info#module>` -- Get self test information
* :ansplugin:`sensor_info module <ieisystem.inmanage.sensor_info#module>` -- Get sensor information
* :ansplugin:`server_info module <ieisystem.inmanage.server_info#module>` -- Get server status information
* :ansplugin:`service_info module <ieisystem.inmanage.service_info#module>` -- Get service information
* :ansplugin:`session_info module <ieisystem.inmanage.session_info#module>` -- Get online session information
* :ansplugin:`smtp_info module <ieisystem.inmanage.smtp_info#module>` -- Get SMTP information
* :ansplugin:`snmp_info module <ieisystem.inmanage.snmp_info#module>` -- Get snmp get/set information
* :ansplugin:`snmp_trap_info module <ieisystem.inmanage.snmp_trap_info#module>` -- Get snmp trap information
* :ansplugin:`ssl_info module <ieisystem.inmanage.ssl_info#module>` -- Get SSL certificate information
* :ansplugin:`support_info module <ieisystem.inmanage.support_info#module>` -- Get support information
* :ansplugin:`system_lock_mode_info module <ieisystem.inmanage.system_lock_mode_info#module>` -- Get system lock mode information
* :ansplugin:`system_log_info module <ieisystem.inmanage.system_log_info#module>` -- Get BMC system log information
* :ansplugin:`temp_info module <ieisystem.inmanage.temp_info#module>` -- Get temp information
* :ansplugin:`threshold_info module <ieisystem.inmanage.threshold_info#module>` -- Get threshold information
* :ansplugin:`uid_info module <ieisystem.inmanage.uid_info#module>` -- Get UID information
* :ansplugin:`update_cpld module <ieisystem.inmanage.update_cpld#module>` -- Update CPLD
* :ansplugin:`update_fw module <ieisystem.inmanage.update_fw#module>` -- Update firmware
* :ansplugin:`update_psu module <ieisystem.inmanage.update_psu#module>` -- Update PSU
* :ansplugin:`upload_ssl module <ieisystem.inmanage.upload_ssl#module>` -- Upload SSL certificate
* :ansplugin:`user module <ieisystem.inmanage.user#module>` -- Manage user
* :ansplugin:`user_group module <ieisystem.inmanage.user_group#module>` -- Manage user group
* :ansplugin:`user_group_info module <ieisystem.inmanage.user_group_info#module>` -- Get user group information
* :ansplugin:`user_info module <ieisystem.inmanage.user_info#module>` -- Get user information
* :ansplugin:`virtual_media_info module <ieisystem.inmanage.virtual_media_info#module>` -- Get Virtual Media information
* :ansplugin:`volt_info module <ieisystem.inmanage.volt_info#module>` -- Get volt information

.. toctree::
    :maxdepth: 1
    :hidden:

    ad_group_module
    ad_group_info_module
    ad_info_module
    adapter_info_module
    add_ldisk_module
    alert_policy_info_module
    audit_log_info_module
    auto_capture_info_module
    backplane_info_module
    backup_module
    bios_export_module
    bios_import_module
    bios_info_module
    bmc_info_module
    boot_image_info_module
    boot_option_info_module
    clear_audit_log_module
    clear_event_log_module
    clear_system_log_module
    collect_blackbox_module
    collect_log_module
    connect_media_info_module
    cpu_info_module
    del_session_module
    dns_info_module
    download_auto_screenshot_module
    download_manual_screenshot_module
    edit_ad_module
    edit_alert_policy_module
    edit_auto_capture_module
    edit_bios_module
    edit_boot_image_module
    edit_boot_option_module
    edit_connect_media_module
    edit_dns_module
    edit_event_log_policy_module
    edit_fan_module
    edit_fru_module
    edit_ipv4_module
    edit_ipv6_module
    edit_kvm_module
    edit_ldap_module
    edit_ldisk_module
    edit_log_setting_module
    edit_m6_log_setting_module
    edit_manual_capture_module
    edit_media_instance_module
    edit_ncsi_module
    edit_network_module
    edit_network_bond_module
    edit_network_link_module
    edit_ntp_module
    edit_pdisk_module
    edit_power_budget_module
    edit_power_restore_module
    edit_power_status_module
    edit_preserve_config_module
    edit_psu_config_module
    edit_psu_peak_module
    edit_restore_factory_default_module
    edit_service_module
    edit_smtp_module
    edit_smtp_com_module
    edit_smtp_dest_module
    edit_snmp_module
    edit_snmp_trap_module
    edit_system_lock_mode_module
    edit_threshold_module
    edit_uid_module
    edit_virtual_media_module
    edit_vlan_module
    event_log_info_module
    event_log_policy_info_module
    fan_info_module
    fru_info_module
    fw_version_info_module
    generate_ssl_module
    gpu_info_module
    hard_disk_info_module
    hba_info_module
    kvm_info_module
    ldap_group_module
    ldap_group_info_module
    ldap_info_module
    ldisk_info_module
    log_setting_info_module
    media_instance_info_module
    mem_info_module
    ncsi_info_module
    network_bond_info_module
    network_info_module
    network_link_info_module
    ntp_info_module
    onboard_disk_info_module
    pcie_info_module
    pdisk_info_module
    power_budget_info_module
    power_consumption_info_module
    power_restore_info_module
    power_status_info_module
    preserve_config_info_module
    psu_config_info_module
    psu_info_module
    psu_peak_info_module
    raid_info_module
    reset_bmc_module
    reset_kvm_module
    restore_module
    self_test_info_module
    sensor_info_module
    server_info_module
    service_info_module
    session_info_module
    smtp_info_module
    snmp_info_module
    snmp_trap_info_module
    ssl_info_module
    support_info_module
    system_lock_mode_info_module
    system_log_info_module
    temp_info_module
    threshold_info_module
    uid_info_module
    update_cpld_module
    update_fw_module
    update_psu_module
    upload_ssl_module
    user_module
    user_group_module
    user_group_info_module
    user_info_module
    virtual_media_info_module
    volt_info_module
