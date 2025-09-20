from odoo import models, fields, api

class AccountMove(models.Model):
    _inherit = 'account.move'

    payment_type = fields.Selection([
        ('credit', 'Credit Customer'),
        ('bank', 'Bank'),
        ('cash', 'Cash'),
    ], string="Payment Type")

    payment_type_label = fields.Char(string='Payment Type (Label)', compute='_compute_payment_type_label')

    @api.depends('payment_type')
    def _compute_payment_type_label(self):
        for rec in self:
            if rec.payment_type:
                # الحصول على اسم الخيار من تعريف الحقل
                rec.payment_type_label = dict(rec._fields['payment_type'].selection).get(rec.payment_type)
            else:
                rec.payment_type_label = ''
