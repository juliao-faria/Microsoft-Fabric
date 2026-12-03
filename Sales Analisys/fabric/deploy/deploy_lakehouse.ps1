# Crea el Lakehouse con schemas habilitados si no existe (idempotente).
# Uso: .\deploy_lakehouse.ps1 [-WorkspaceName ws_sales_analysis_dev] [-LakehouseName lh_sales_analysis]
param(
    [string]$WorkspaceName = 'ws_sales_analysis_dev',
    [string]$LakehouseName = 'lh_sales_analysis'
)

. "$PSScriptRoot\common.ps1"

$workspaceId = Get-WorkspaceId -WorkspaceName $WorkspaceName
Write-Host "Workspace '$WorkspaceName': $workspaceId"

$existing = Get-FabricItem -WorkspaceId $workspaceId -Type 'Lakehouse' -DisplayName $LakehouseName
if ($existing) {
    Write-Host "El Lakehouse '$LakehouseName' ya existe ($($existing.id)). Nada que hacer."
    return
}

$body = @{
    displayName     = $LakehouseName
    description     = 'Lakehouse del proyecto Sales Analysis con schemas bronze, silver y gold'
    creationPayload = @{ enableSchemas = $true }
}
$response = Invoke-Fabric -Method POST -Path "/workspaces/$workspaceId/lakehouses" -Body $body
Wait-FabricOperation -Response $response | Out-Null

$created = Get-FabricItem -WorkspaceId $workspaceId -Type 'Lakehouse' -DisplayName $LakehouseName
Write-Host "Lakehouse '$LakehouseName' creado ($($created.id))."
