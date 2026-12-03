# Funciones compartidas para los scripts de despliegue en Microsoft Fabric.
# Requiere Azure CLI con sesión iniciada (az login). No almacena secretos.

$ErrorActionPreference = 'Stop'
$script:FabricApi = 'https://api.fabric.microsoft.com/v1'

function Get-FabricToken {
    $token = az account get-access-token --resource https://api.fabric.microsoft.com --query accessToken -o tsv
    if (-not $token) { throw 'No se pudo obtener el token. Ejecuta "az login" primero.' }
    return $token
}

function Invoke-Fabric {
    param(
        [Parameter(Mandatory)][string]$Method,
        [Parameter(Mandatory)][string]$Path,
        $Body = $null
    )
    $headers = @{ Authorization = "Bearer $(Get-FabricToken)" }
    $params = @{
        Method = $Method
        Uri = "$script:FabricApi$Path"
        Headers = $headers
        ContentType = 'application/json'
        ResponseHeadersVariable = 'respHeaders'
        StatusCodeVariable = 'statusCode'
        SkipHttpErrorCheck = $true
    }
    if ($null -ne $Body) { $params.Body = ($Body | ConvertTo-Json -Depth 20) }
    $result = Invoke-RestMethod @params
    if ($statusCode -ge 400) {
        throw "Fabric API $Method $Path devolvió $statusCode : $($result | ConvertTo-Json -Depth 10 -Compress)"
    }
    return [pscustomobject]@{ Status = $statusCode; Headers = $respHeaders; Body = $result }
}

# Espera a que termine una operación de larga duración (HTTP 202 con cabecera Location).
function Wait-FabricOperation {
    param([Parameter(Mandatory)]$Response, [int]$TimeoutSeconds = 600)
    if ($Response.Status -ne 202) { return $Response.Body }
    $location = @($Response.Headers['Location'])[0]
    $deadline = (Get-Date).AddSeconds($TimeoutSeconds)
    while ((Get-Date) -lt $deadline) {
        Start-Sleep -Seconds 5
        $r = Invoke-RestMethod -Uri $location -Headers @{ Authorization = "Bearer $(Get-FabricToken)" } -SkipHttpErrorCheck
        $state = if ($r.status) { $r.status } else { $r.state }
        if ($state -in 'Succeeded', 'Completed') { return $r }
        if ($state -in 'Failed', 'Cancelled', 'Deduped') { throw "La operación terminó con estado $state : $($r | ConvertTo-Json -Depth 10 -Compress)" }
    }
    throw "Tiempo de espera agotado ($TimeoutSeconds s)."
}

function Get-WorkspaceId {
    param([Parameter(Mandatory)][string]$WorkspaceName)
    $ws = (Invoke-Fabric -Method GET -Path '/workspaces').Body.value | Where-Object displayName -eq $WorkspaceName
    if (-not $ws) { throw "No se encontró el workspace '$WorkspaceName' (o no tienes acceso)." }
    return $ws.id
}

function Get-FabricItem {
    param([string]$WorkspaceId, [string]$Type, [string]$DisplayName)
    $items = (Invoke-Fabric -Method GET -Path "/workspaces/$WorkspaceId/items?type=$Type").Body.value
    return $items | Where-Object displayName -eq $DisplayName
}
