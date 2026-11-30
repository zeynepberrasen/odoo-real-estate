from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError
from odoo.tools import float_compare, float_is_zero


class EstateProperty(models.Model):
    _name = "estate.property"
    _description = "Gayrimenkul Tablosu"
    _order = "id desc"

    _check_expected_price = models.Constraint(
        "CHECK(expected_price > 0)",
        "Beklenen fiyat 0'dan büyük olmalıdır.",
    )
    _check_selling_price = models.Constraint(
        "CHECK(selling_price >= 0)",
        "Satış fiyatı negatif olamaz.",
    )

    name = fields.Char(string="Başlık", required=True)
    description = fields.Text(string="Açıklama")
    date_availability = fields.Date(
        string="Müsaitlik Tarihi",
        copy=False,
        default=lambda self: fields.Date.add(fields.Date.today(), months=3),
    )
    expected_price = fields.Float(string="Beklenen Fiyat", required=True)
    selling_price = fields.Float(string="Satış Fiyatı", readonly=True, copy=False)
    bedrooms = fields.Integer(string="Oda Sayısı", default=2)
    living_area = fields.Integer(string="Yaşam Alanı (m²)")
    has_garden = fields.Boolean(string="Bahçe Var mı?")
    garden_area = fields.Integer(string="Bahçe Alanı (m²)")
    total_area = fields.Integer(
        string="Toplam Alan (m²)",
        compute="_compute_total_area",
    )
    active = fields.Boolean(default=True)
    state = fields.Selection(
        selection=[
            ("new", "Yeni"),
            ("offer_received", "Teklif Alındı"),
            ("offer_accepted", "Teklif Kabul Edildi"),
            ("sold", "Satıldı"),
            ("cancelled", "İptal Edildi"),
        ],
        string="Durum",
        required=True,
        copy=False,
        default="new",
    )

    property_type_id = fields.Many2one(
        "estate.property.type",
        string="Gayrimenkul Tipi",
    )
    buyer_id = fields.Many2one("res.partner", string="Alıcı", copy=False)
    sales_person_id = fields.Many2one(
        "res.users",
        string="Emlakçı",
        default=lambda self: self.env.user,
    )
    tag_ids = fields.Many2many("estate.property.tag", string="Etiketler")
    offer_ids = fields.One2many(
        "estate.property.offer",
        "property_id",
        string="Teklifler",
    )
    best_price = fields.Float(
        string="En İyi Teklif",
        compute="_compute_best_price",
    )

    @api.depends("offer_ids.price")
    def _compute_best_price(self):
        for record in self:
            if record.offer_ids:
                record.best_price = max(record.offer_ids.mapped("price"))
            else:
                record.best_price = 0.0

    @api.depends("living_area", "garden_area", "has_garden")
    def _compute_total_area(self):
        for record in self:
            garden = record.garden_area if record.has_garden else 0
            record.total_area = record.living_area + garden

    @api.onchange("has_garden")
    def _onchange_has_garden(self):
        if self.has_garden:
            if not self.garden_area:
                self.garden_area = 10
        else:
            self.garden_area = 0

    @api.constrains("expected_price", "selling_price")
    def _check_valid_selling_price(self):
        for record in self:
            if (
                not float_is_zero(record.selling_price, precision_digits=2)
                and float_compare(
                    record.selling_price,
                    0.9 * record.expected_price,
                    precision_digits=2,
                )
                < 0
            ):
                raise ValidationError(
                    "Satış fiyatı, beklenen fiyatın %90'ından az olamaz."
                )

    @api.ondelete(at_uninstall=False)
    def _unlink_if_new_or_cancelled(self):
        for record in self:
            if record.state not in ("new", "cancelled"):
                raise UserError(
                    "Sadece 'Yeni' veya 'İptal Edildi' durumundaki gayrimenkuller silinebilir."
                )

    def cancel_property(self):
        for record in self:
            if record.state == "sold":
                raise UserError("Satılmış gayrimenkuller iptal edilemez.")
            record.state = "cancelled"
        return True

    def sell_property(self):
        for record in self:
            if record.state == "cancelled":
                raise UserError("İptal edilmiş gayrimenkuller satılamaz.")
            record.state = "sold"
        return True
