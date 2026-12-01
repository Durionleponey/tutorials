from odoo import models

class InheritedModel(models.Model):
    _inherit = "estate.property"#look for model in the manifest

    def action_set_as_sold(self):

        for propri in self:

            my_dic = {}

            my_dic["partner_id"] = propri.buyer_id.id
            my_dic["move_type"] = 'out_invoice'


            self.env['account.move'].create(my_dic)#create a object with code and feed the create fonction with my_dic

            print("hello from children 🐔🐔")
        return super().action_set_as_sold()