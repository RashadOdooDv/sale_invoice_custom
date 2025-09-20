from odoo import models, fields

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    payment_type = fields.Selection([
        ('credit', 'Credit Customer'),
        ('bank', 'Bank'),
        ('cash', 'Cash'),
    ], string="Payment Type")

    def _prepare_invoice(self):
        res = super()._prepare_invoice()
        res['payment_type'] = self.payment_type
        return res
