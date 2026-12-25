# -*- coding: utf-8 -*-
from odoo import models, fields, api

class LmsReport(models.AbstractModel):

   _name = 'report.learning_management.lms_report_details'

   @api.model
   def _get_report_values(self, docids, data=None):
       wizard = self.env['lms.report.wizard'].browse(docids)
       print(wizard)
       domain=[]

       if wizard.period and wizard.date_end:
           domain = [('date','>=',wizard.period),('date','<=',wizard.date_end)]
           report_period = (f"{wizard.period.strftime('%d/%m/%Y')}  to " f"{wizard.date_end.strftime('%d/%m/%Y')}")
       elif wizard.period:
           domain=[('date','=',wizard.period)]
           report_period = wizard.period.strftime('%d/%m/%Y')

       if domain:
           date_enrollments = self.env['lms.enrollment'].search(domain)
       else:
           date_enrollments = self.env['lms.enrollment'].search([])
           report_period = "All Dates"

       if domain and wizard.enrollment_ids:
           enrollments = date_enrollments | wizard.enrollment_ids
       elif domain:
           enrollments = date_enrollments
       elif wizard.enrollment_ids:
           enrollments = wizard.enrollment_ids
       else:
           enrollments = self.env['lms.enrollment'].search([])

       states = enrollments.mapped('state')
       a = set(states)
       if len(a)>1:
           common_state = False
       else:
           common_state = ','.join(a)

       report_lines=[]
       for index, enrollment in enumerate(enrollments, start=1):
           report_lines.append({
               'sl_no': index,
               'enrollment': enrollment,
               'amount': enrollment.course_fee,
               'scholarship_applied': bool(enrollment.scholarship_ids),
           })
       return{
           'doc_ids': enrollments.ids,
           'doc_model': 'lms.enrollment',
           'docs': enrollments,
           'report_lines': report_lines,
           'report_period': report_period,
           'common_state': common_state,
       }