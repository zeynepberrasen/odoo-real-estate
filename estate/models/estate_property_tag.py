from odoo import fields, models


class EstatePropertyTag(models.Model):
    _name = "estate.property.tag"
    _description = "Gayrimenkul Etiket Tablosu"
    _order = "name"

    _unique_tag_name = models.Constraint(
        "UNIQUE(name)",
        "Etiket adı benzersiz olmalıdır.",
    )

    name = fields.Char(string="Etiket Adı", required=True)
    color = fields.Integer(string="Renk")
