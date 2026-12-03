# Despliega (si falta) y ejecuta nb_setup_create_schemas con lh_sales_analysis como Lakehouse por defecto.
# Crea los schemas bronze, silver y gold. Idempotente.
# Uso: .\run_setup_notebook.ps1 [-WorkspaceName ws_sales_analysis_dev] [-LakehouseName lh_sales_analysis]
param(
    [string]$WorkspaceName = 'ws_sales_analysis_dev',
    [string]$LakehouseName = 'lh_sales_analysis',
    [string]$NotebookName  = 'nb_setup_create_schemas'
)

. "$PSScriptRoot\common.ps1"

$workspaceId = Get-WorkspaceId -WorkspaceName $WorkspaceName
$lakehouse = Get-FabricItem -WorkspaceId $workspaceId -Type 'Lakehouse' -DisplayName $LakehouseName
if (-not $lakehouse) { throw "El Lakehouse '$LakehouseName' no existe. Ejecuta antes deploy_lakehouse.ps1 (o sincroniza Git)." }

# 1. Asegurar que el notebook existe en el workspace
$notebook = Get-FabricItem -WorkspaceId $workspaceId -Type 'Notebook' -DisplayName $NotebookName
if (-not $notebook) {
    $folder = Join-Path $PSScriptRoot "..\$NotebookName.Notebook"
    $toB64 = { param($f) [Convert]::ToBase64String([IO.File]::ReadAllBytes((Join-Path $folder $f))) }
    $body = @{
        displayName = $NotebookName
        definition  = @{
            format = 'fabricGitSource'
            parts  = @(
                @{ path = 'notebook-content.py'; payload = (& $toB64 'notebook-content.py'); payloadType = 'InlineBase64' },
                @{ path = '.platform';           payload = (& $toB64 '.platform');           payloadType = 'InlineBase64' }
            )
        }
    }
    $response = Invoke-Fabric -Method POST -Path "/workspaces/$workspaceId/notebooks" -Body $body
    Wait-FabricOperation -Response $response | Out-Null
    $notebook = Get-FabricItem -WorkspaceId $workspaceId -Type 'Notebook' -DisplayName $NotebookName
    Write-Host "Notebook '$NotebookName' creado ($($notebook.id))."
}

# 2. Ejecutarlo con el Lakehouse por defecto
$run = @{
    executionData = @{
        configuration = @{
            defaultLakehouse = @{ name = $LakehouseName; id = $lakehouse.id; workspaceId = $workspaceId }
        }
    }
}
$response = Invoke-Fabric -Method POST -Path "/workspaces/$workspaceId/items/$($notebook.id)/jobs/instances?jobType=RunNotebook" -Body $run
Write-Host 'Notebook en ejecución, esperando resultado...'
Wait-FabricOperation -Response $response | Out-Null
Write-Host "Schemas bronze, silver y gold creados en '$LakehouseName'."
