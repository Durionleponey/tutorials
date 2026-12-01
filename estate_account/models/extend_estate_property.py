from odoo import models
from odoo import Command

class InheritedModel(models.Model):
    _inherit = "estate.property"#look for model in the manifest

    def action_set_as_sold(self):

        for propri in self:

            my_dic = {}

            lign1 = Command.create({
                "name": f'{propri.name} -- 6% of the value',
                "quantity": 1,
                "price_unit": (propri.selling_price/100)*6
            })

            lign2 = Command.create({
                "name": f'{propri.name} -- adminatritive fee',
                "quantity": 1,
                "price_unit": 100.00
            })

            all_lign = []


            all_lign.append(lign1)
            all_lign.append(lign2)



            my_dic["partner_id"] = propri.buyer_id.id
            my_dic["move_type"] = 'out_invoice'
            my_dic["invoice_line_ids"]= all_lign


            self.env['account.move'].create(my_dic)#create a object with code and feed the create fonction with my_dic

            print("hello from children 🐔🐔")
        return super().action_set_as_sold()