# -*- coding: utf-8 -*-
{
   'name': 'LMS Web Page',
   'version': '20.0.0.0.0',
   'summary': 'A module for lms web page in Odoo.',
   'author': 'Hadhi',
   'category': 'Website',
   'installable': True,
   'application': True,
   'auto_install': False,
   'depends': ['base','website','learning_management'],
   'data': ['views/homepage_templates.xml',
            'views/enrollments_list_template.xml',
            'views/enrollment_create_template.xml',
            'views/scholarships_list_template.xml',
            'views/scholarship_create_template.xml'
  ],
}
