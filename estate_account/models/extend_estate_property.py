from odoo import models

class InheritedModel(models.Model):
    _inherit = "estate.property"#look for model in the manifest

    print("hello from children 🐔🐔")

    def action_set_as_sold(self):
        return super().action_set_as_sold()