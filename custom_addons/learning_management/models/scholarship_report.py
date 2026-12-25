# -*- coding: utf-8 -*-
from odoo import models, fields, api

class ScholarshipReport(models.AbstractModel):

   _name = 'report.learning_management.scholarship_report_details'

   @api.model
   def _get_report_values(self, docids, data=None):
       wizard = self.env['scholarship.report.wizard'].browse(docids)
       domain=[]
       if wizard.state:
           domain=[('state','=',wizard.state)]
           state_scholarships = self.env['lms.scholarship'].search(domain)

       if wizard.enrollment_ids and wizard.state:
           scholarships = wizard.enrollment_ids.all_scholarships | state_scholarships
       elif wizard.enrollment_ids:
           scholarships = wizard.enrollment_ids.all_scholarships
       elif wizard.state:
           scholarships = state_scholarships
       else:
           scholarships = self.env['lms.scholarship'].search([])

       students = scholarships.mapped('student_id.name')
       a = set(students)
       if len(a) > 1:
           unique_students = False
       else:
           unique_students = ','.join(a)

       report_lines=[]
       for index, scholarship in enumerate(scholarships, start=1):
           a = scholarship.course_id.list_price
           amount_to_pay = a - scholarship.discount_amount
           report_lines.append({
               'sl_no': index,
               'scholarship': scholarship,
               'amount_to_pay': amount_to_pay,
           })
       return{
           'doc_ids': scholarships.ids,
           'doc_model': 'lms.scholarship',
           'report_lines': report_lines,
           'unique_students': unique_students,
       }