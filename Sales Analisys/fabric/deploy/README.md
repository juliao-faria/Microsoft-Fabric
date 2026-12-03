# Despliegue de lh_sales_analysis

Crea el Lakehouse `lh_sales_analysis` con los schemas `bronze`, `silver` y `gold` en un workspace de Fabric.
Por defecto apunta a `ws_sales_analysis_dev`; para otros entornos pasa `-WorkspaceName`.

## Prerrequisitos
- Workspace existente con capacidad Fabric asignada y tu usuario como Admin/Member.
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) y sesión iniciada: `az login`.
- PowerShell 7+ (usa `-SkipHttpErrorCheck` y `-StatusCodeVariable`).

## Opción A — Git integration (recomendada)
1. En el workspace: *Workspace settings → Git integration* → conectar este repo, rama `main`, carpeta `Sales Analisys/fabric`.
2. Sincronizar: se crean `lh_sales_analysis` y `nb_00_setup_schemas`.
3. Abrir `nb_00_setup_schemas`, adjuntar `lh_sales_analysis` como Lakehouse por defecto (paso manual, el notebook no lo lleva fijado) y ejecutar; o usar `run_setup_notebook.ps1`, que lo adjunta solo.

## Opción B — Scripts (REST API)
```powershell
.\deploy_lakehouse.ps1 -WorkspaceName ws_sales_analysis_dev
.\run_setup_notebook.ps1 -WorkspaceName ws_sales_analysis_dev
```
Ambos son idempotentes: se pueden repetir sin duplicar ni fallar.

## Verificación
- El Lakehouse aparece en el workspace y en *Tables* se ven `bronze`, `silver` y `gold`.
- `SHOW SCHEMAS` en un notebook con el Lakehouse adjunto devuelve los tres schemas.

## Notas
- Los schemas no se guardan en Git; por eso existe el notebook de setup.
- Sin secretos en el repo: la autenticación usa la sesión de `az login`.
