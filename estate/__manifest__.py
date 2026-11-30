{
    "name": "Real Estate",
    "version": "19.0.1.0.0",
    "summary": "Gayrimenkul ilan, teklif ve satış yönetim modülü",
    "description": """
Odoo 19 için geliştirilmiş Gayrimenkul (Real Estate) yönetim modülü.
Gayrimenkul ilanları, tipleri, etiketleri ve alıcı tekliflerinin
takibini ve satış sürecini yönetir.
    """,
    "category": "Real Estate/Brokerage",
    "author": "Zeynep Berra Şen",
    "license": "LGPL-3",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/estate_property_views.xml",
        "views/estate_property_type_views.xml",
        "views/estate_property_offer_views.xml",
        "views/estate_property_tag_views.xml",
        "views/res_users_views.xml",
        "views/estate_menus.xml",
    ],
    "application": True,
    "installable": True,
}
