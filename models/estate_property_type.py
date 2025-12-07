from odoo import fields, models

class EstatePropertyType(models.Model):
    _name = 'estate.property.type'
    _description = 'Property Type'
    _order = 'sequence'

    sequence = fields.Integer(default=1, help='Order of property types. lower appears first.')
    name = fields.Char(string='Property Type', required=True)
    property_ids = fields.One2many(comodel_name='estate.property', inverse_name='property_type_id')
    
    _sql_constraints = [('name_unique', 'UNIQUE(name)', 'A property type with this name already exists!')]