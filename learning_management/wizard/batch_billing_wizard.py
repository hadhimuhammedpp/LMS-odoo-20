from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class BatchBillingWizard(models.TransientModel):
    _name = 'lms.batch.billing.wizard'
    _description = 'Batch Billing Confirmation Wizard'

    batch_id=fields.Many2one('lms.batch', string='Batch',required=True,readonly=True)
    total_count = fields.Integer(string='Total Enrollments',compute='_compute_counts')
    invoiced_count = fields.Integer(string='Already Invoiced',compute='_compute_counts')
    uninvoiced_count = fields.Integer(string='Not invoiced',compute='_compute_counts')
    eligible_count = fields.Integer(string='ready for billing',compute='_compute_counts')
    not_eligible_count = fields.Integer(string='Not ready for billing',compute='_compute_counts')

    @api.depends('batch_id','batch_id.enrollment_ids','batch_id.enrollment_ids.invoice_id','batch_id.enrollment_ids.state')
    def _compute_counts(self):
        for record in self:
            enrollments=record.batch_id.enrollment_ids
            invoiced=enrollments.filtered(lambda e: e.invoice_id)
            uninvoiced=enrollments.filtered(lambda e: not e.invoice_id)
            eligible=uninvoiced.filtered(lambda e: e.state in ['confirm','done'])
            record.total_count=len(enrollments)
            record.invoiced_count=len(invoiced)
            record.uninvoiced_count=len(uninvoiced)
            record.eligible_count=len(eligible)
            record.not_eligible_count=len(uninvoiced - eligible)

    def action_confirm_billing(self):
        self.ensure_one()
        if not self.eligible_count:
            raise UserError('there are no eligible enrollments for billing')
        self.batch_id.generate_uninvoiced_invoices()
        return{
            'type': 'ir.actions.act_window_close',
        }