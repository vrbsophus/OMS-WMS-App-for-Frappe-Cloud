MODULE_NAME = "OMS WMS"
APP_NAME = "oms_wms"
APP_TITLE = "OMS WMS"


def after_install():
    ensure_module_def()


def after_migrate():
    ensure_module_def()


def ensure_module_def():
    """Create the Frappe Module Def used to show this app inside Desk."""
    import frappe

    if frappe.db.exists("Module Def", MODULE_NAME):
        module_def = frappe.get_doc("Module Def", MODULE_NAME)
        changed = False
        if module_def.app_name != APP_NAME:
            module_def.app_name = APP_NAME
            changed = True
        if getattr(module_def, "package", None) != APP_TITLE:
            module_def.package = APP_TITLE
            changed = True
        if changed:
            module_def.save(ignore_permissions=True)
        return module_def

    module_def = frappe.get_doc(
        {
            "doctype": "Module Def",
            "module_name": MODULE_NAME,
            "app_name": APP_NAME,
            "package": APP_TITLE,
        }
    )
    module_def.insert(ignore_permissions=True)
    return module_def
