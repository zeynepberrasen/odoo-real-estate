from odoo import api, fields, models
from odoo.exceptions import UserError


class EstatePropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Gayrimenkul Teklifleri Tablosu"
    _order = "price desc"

    _check_offer_price = models.Constraint(
        "CHECK(price > 0)",
        "Teklif fiyatı 0'dan büyük olmalıdır.",
    )

    price = fields.Float(string="Fiyat", required=True)
    status = fields.Selection(
        selection=[
            ("accepted", "Kabul Edildi"),
            ("refused", "Reddedildi"),
        ],
        string="Durum",
        copy=False,
    )
    partner_id = fields.Many2one("res.partner", string="Teklif Veren", required=True)
    property_id = fields.Many2one(
        "estate.property",
        string="Gayrimenkul",
        required=True,
        ondelete="cascade",
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            property_id = vals.get("property_id")
            if property_id:
                prop = self.env["estate.property"].browse(property_id)
                if prop.state in ("offer_accepted", "sold", "cancelled"):
                    raise UserError(
                        "Teklifi kabul edilmiş, satılmış veya iptal edilmiş bir gayrimenkule yeni teklif eklenemez."
                    )
                if prop.state == "new":
                    prop.state = "offer_received"
        return super().create(vals_list)

    def refuse_offer(self):
        for record in self:
            if record.status == "accepted":
                raise UserError("Kabul edilmiş teklifler reddedilemez.")
            record.status = "refused"
        return True

    def accept_offer(self):
        for record in self:
            if record.property_id.state == "offer_accepted":
                raise UserError("Bu gayrimenkul için zaten kabul edilmiş bir teklif var.")
            if record.property_id.state in ("sold", "cancelled"):
                raise UserError(
                    "Satılmış veya iptal edilmiş bir gayrimenkul için teklif kabul edilemez."
                )

            record.status = "accepted"
            record.property_id.write(
                {
                    "buyer_id": record.partner_id.id,
                    "selling_price": record.price,
                    "state": "offer_accepted",
                }
            )
        return True
