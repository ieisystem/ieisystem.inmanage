# -*- coding:utf-8 -*-
# Copyright(C) 2023 IEIT Inc. All Rights Reserved.

from __future__ import (absolute_import, division, print_function)

__metaclass__ = type

try:
    import inmanage
    inmanage_msg = ''
    inmanage_temp = True
except ImportError as e:
    inmanage_msg = str(e)
    inmanage_temp = False
from ansible.module_utils.basic import env_fallback

inmanage_provider_spec = {
    'host': dict(type='str'),
    'username': dict(type='str', fallback=(env_fallback, ['ANSIBLE_NET_USERNAME'])),
    'password': dict(type='str', fallback=(env_fallback, ['ANSIBLE_NET_PASSWORD']), no_log=True),
}
inmanage_argument_spec = {
    'provider': dict(type='dict', options=inmanage_provider_spec),
}
inmanage_top_spec = {
    'host': dict(type='str'),
    'username': dict(type='str', fallback=(env_fallback, ['ANSIBLE_NET_USERNAME'])),
    'password': dict(type='str', fallback=(env_fallback, ['ANSIBLE_NET_PASSWORD']), no_log=True),
}
inmanage_argument_spec.update(inmanage_top_spec)


def load_params(module):
    """load_params"""
    provider = module.params.get('provider') or dict()
    for key, value in provider.items():
        if key in inmanage_argument_spec:
            if module.params.get(key) is None and value is not None:
                module.params[key] = value


def get_connection(module):
    """get_connection"""
    load_params(module)
    # result = dict()
    # if module.check_mode:
    #     result['changed'] = True
    #     result['state'] = 'Success'
    #     result['message'] = module.params['subcommand']
    # else:
    dict_param = module.params
    if not inmanage_temp:
        module.fail_json(msg='Failed to import inmanage SDK: ' + inmanage_msg +
                         '. Please install inmanage and its dependencies (for example: pip install "inmanage>=1.4.3").')
    result = inmanage.main(dict_param)
    # The SDK returns capitalized keys 'State'/'Message', while RETURN documents
    # lowercase 'state'/'message'. Expose both for backward compatibility.
    if isinstance(result, dict):
        if 'State' in result:
            result['state'] = result['State']
            if result['State'] != 'Success':
                result['failed'] = True
        if 'Message' in result:
            result['message'] = result['Message']
            if result.get('failed') and 'msg' not in result:
                message = result['Message']
                result['msg'] = ('; '.join(str(m) for m in message)
                                 if isinstance(message, (list, tuple)) else str(message))
    return result
