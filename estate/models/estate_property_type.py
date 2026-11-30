from odoo import fields, models


class EstatePropertyType(models.Model):
    _name = "estate.property.type"
    _description = "Gayrimenkul Tipi Tablosu"
    _order = "name"

    _unique_type_name = models.Constraint(
        "UNIQUE(name)",
        "Gayrimenkul tipi adı benzersiz olmalıdır.",
    )

    name = fields.Char(string="Tip Adı", required=True)
    property_ids = fields.One2many(
        "estate.property",
        "property_type_id",
        string="Gayrimenkuller",
    )
