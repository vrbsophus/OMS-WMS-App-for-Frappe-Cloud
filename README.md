# OMS WMS App for Frappe Cloud

This repository contains a small Frappe custom app that adds an **OMS WMS**
module to ERPNext/Frappe sites. It is intended to be installed as a custom app
on Frappe Cloud, so ERPNext itself does not need to be modified.

## What the app adds

- Frappe app package: `oms_wms`
- ERPNext/Frappe module: `OMS WMS`
- Desk module entry for older Frappe versions
- Workspace record for current Frappe versions
- Idempotent install/migrate hook that creates or updates the `Module Def`

## Install on Frappe Cloud

1. Push this repository to GitHub.
2. In Frappe Cloud, open your bench or site group.
3. Add this repository as a custom app.
4. Install the `oms_wms` app on the ERPNext site.
5. Run migrate from Frappe Cloud if it is not run automatically.

After installation, Desk should show the **OMS WMS** module/workspace.

## Install locally with bench

From a Frappe bench:

```bash
bench get-app https://github.com/vrbsophus/OMS-WMS-App-for-Frappe-Cloud
bench --site your-site-name install-app oms_wms
bench --site your-site-name migrate
```

If the app is already installed and you only need to re-create the module
record, run:

```bash
bench --site your-site-name execute oms_wms.install.ensure_module_def
```

## Development

Package files are kept intentionally small so the app can be extended with
DocTypes, reports, dashboards, and integrations under `oms_wms/oms_wms/`.
