# -*- coding: utf-8 -*-
{
    'name': 'Learning Management Software',
    'summary': 'LMS by ABC Learning Academy',
    'version': '20.0.0.0.0',
    'description': "This is a Learning Management Software for ABC Learning Academy",
    'depends': ['base', 'sale', 'mail','contacts', 'crm', 'account','base_automation'],
    'sequence': 0,
    'application': True,
    'installable': True,
    'category': 'Education',
    'data': [
        'security/groups.xml',
        'security/ir.access.csv',
        'views/lms_students_view.xml',
        'data/sequence.xml',
        'data/product_data.xml',
        'views/lms_scholarship_views.xml',
        'views/lms_enrollment_views.xml',
        'views/lms_batch_views.xml',
        'views/lms_courses_view.xml',
        'wizard/lms_report_view.xml',
        'wizard/scholarship_report_view.xml',
        'wizard/batch_billing_wizard_views.xml',
        'views/lms_menus.xml',
        'data/ir_cron.xml',
        'data/mail_template.xml',
        'views/account_move_views.xml',
        'data/server_action.xml',
        'reports/lms_report.xml',
        'reports/lms_report_template.xml',
        'reports/scholarship_report.xml',
        'reports/scholarship_report_template.xml',
    ],
    'assets':{
        'web.assets_backend':[
            'learning_management/static/src/js/lms_xlsx_report.js'
        ]
    }
}
