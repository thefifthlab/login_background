# -*- coding: utf-8 -*-
{
    'name': 'Login Background And Styles',
    'summary': 'The new configurable Odoo Web Login Screen',

    'summary': """
    You can customised login page like add background image or color and change position of login form.
    """,

    'author': "The Fifthlab Limited",
    'website': "https://www.thefifthlab.com",

    'category': 'Uncategorized',
    'version': '18.0',

    # any module necessary for this one to work correctly
    'depends': ['base', 'base_setup', 'web', 'auth_signup'],

    'data': [
        'security/ir.model.access.csv',
        'views/res_config_settings_views.xml',
        'views/login_image.xml',
        'templates/left_login_template.xml',
        'templates/right_login_template.xml',
        'templates/middle_login_template.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'login_background/static/src/css/web_login_style.css',
        ]
    },
    'qweb': [
    ],
    'installable': True,
    'application': True,
    'images': ['static/description/banner.png'],
    'license': 'AGPL-3',

}

