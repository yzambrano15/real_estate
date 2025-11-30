from odoo import fields, models

class EstatePropertyType(models.Model):
    _name = 'estate.property.type'
    _description = 'Property Type'

    name = fields.Char(string='Property Type', required=True)
    description = fields.Text(string='Description')
    
    _sql_constraints = [('name_unique', 'UNIQUE(name)', 'A property type with this name already exists!')]