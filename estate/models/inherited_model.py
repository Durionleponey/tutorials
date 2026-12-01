from odoo import fields, models

class InheritedModel(models.Model):
    _inherit = "res.users"

    property_ids = fields.One2many("estate.property","saleperson_id",
                                   domain=[('state', 'not in' ,('cancelled','sold','offer Accepted'))])

#class AccountMoveLine(models.Model):
#    _inherit = 'account.move.line'
#
#    vehicle_id = fields.Many2one('fleet.vehicle', string='Vehicle')
#    need_vehicle = fields.Boolean(compute='_compute_need_vehicle',
#        help="Technical field to decide whether the vehicle_id field is editable")
#
#    def _compute_need_vehicle(self):
#        self.need_vehicle = False