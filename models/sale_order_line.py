from odoo import models, fields

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    product_packaging_id = fields.Many2one('product.packaging', string="Packaging")
    product_packaging_qty = fields.Float(string="Packaging Qty")

    def _prepare_invoice_line(self):
        res = super()._prepare_invoice_line()
        res.update({
            'product_packaging_id': self.product_packaging_id.id or False,
            'product_packaging_qty': self.product_packaging_qty or 0.0,
        })
        return res
