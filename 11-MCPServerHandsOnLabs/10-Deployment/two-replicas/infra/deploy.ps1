<#
.SYNOPSIS
    Optional, budget-capped deployment of the two-replica lab to Azure Container Apps.

.DESCRIPTION
    UNVERIFIED: the course authors didn't run this script. It creates billable resources:
    a container registry (Basic), a storage account, a Log Analytics workspace, and a container app.
    Run -Teardown as soon as you've measured. A budget only alerts you; it doesn't stop spending.

.EXAMPLE
    ./deploy.ps1 -ResourceGroup rg-two-replicas -Location swedencentral -BudgetAmount 5 -BudgetEmail you@example.com

.EXAMPLE
    ./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
#>
#Requires -Version 7.2
[CmdletBinding()]
param(
    [Parameter(Mandatory)] [string] $ResourceGroup,
    [string] $Location,
    [int] $BudgetAmount,
    [string[]] $BudgetEmail,
    [ValidateRange(1, 2)] [int] $MaxReplicas = 2,
    [switch] $Teardown
)

$ErrorActionPreference = 'Stop'

function Invoke-Az {
    $output = az @args
    if ($LASTEXITCODE -ne 0) { throw "az $($args[0..1] -join ' ') failed with exit code $LASTEXITCODE" }
    return $output
}

function New-Token {
    $bytes = [Security.Cryptography.RandomNumberGenerator]::GetBytes(32)
    return [Convert]::ToBase64String($bytes).TrimEnd('=').Replace('+', '-').Replace('/', '_')
}

if ($Teardown) {
    # The budget is a Cost Management object scoped to the group; delete it explicitly, then the group.
    az consumption budget delete --budget-name budget-two-replicas --resource-group $ResourceGroup --output none
    if ($LASTEXITCODE -ne 0) { Write-Warning 'Budget not deleted; check Cost Management > Budgets.' }
    Invoke-Az group delete --name $ResourceGroup --yes --no-wait | Out-Null
    Write-Host "Deletion of $ResourceGroup started. Check it with: az group exists --name $ResourceGroup"
    return
}

if (-not $Location -or $BudgetAmount -lt 1 -or -not $BudgetEmail) {
    throw 'Deploying needs -Location, -BudgetAmount (a number you are willing to spend) and -BudgetEmail.'
}

$here = $PSScriptRoot
$subscription = Invoke-Az account show --query id --output tsv
$hash = [Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes("$subscription/$ResourceGroup"))
$acrName = 'tworep' + ([Convert]::ToHexString($hash).Substring(0, 12).ToLowerInvariant())

Invoke-Az group create --name $ResourceGroup --location $Location --output none
Invoke-Az acr create --name $acrName --resource-group $ResourceGroup --sku Basic --admin-enabled false --output none
# ACR Tasks builds the image in Azure, so you don't need Docker locally.
Invoke-Az acr build --registry $acrName --image two-replicas:v1 (Join-Path $here '..\solution\python') --output none
$image = "$(Invoke-Az acr show --name $acrName --query loginServer --output tsv)/two-replicas:v1"

$alice = New-Token
$bob = New-Token
$tokens = @{ $alice = 'alice'; $bob = 'bob' } | ConvertTo-Json -Compress
$parameters = @{
    '$schema'      = 'https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#'
    contentVersion = '1.0.0.0'
    parameters     = @{
        acrName             = @{ value = $acrName }
        image               = @{ value = $image }
        tokensJson          = @{ value = $tokens }
        maxReplicas         = @{ value = $MaxReplicas }
        budgetAmount        = @{ value = $BudgetAmount }
        budgetContactEmails = @{ value = @($BudgetEmail) }
    }
}
# Pass secrets in a short-lived file so they don't appear in the process list.
$parameterFile = New-TemporaryFile
try {
    $parameters | ConvertTo-Json -Depth 5 | Set-Content -Path $parameterFile -Encoding utf8
    $mcpUrl = Invoke-Az deployment group create --resource-group $ResourceGroup `
        --template-file (Join-Path $here 'main.bicep') --parameters "@$parameterFile" `
        --query properties.outputs.mcpUrl.value --output tsv
}
finally {
    Remove-Item $parameterFile -Force
}

# Tokens stay in this PowerShell session's environment only; they're never printed.
$env:TWO_REPLICAS_TOKEN = $alice
$env:TWO_REPLICAS_BOB_TOKEN = $bob
Write-Host "Deployed (minReplicas 0, maxReplicas $MaxReplicas): $mcpUrl"
Write-Host "Measure from ../solution/python: python client.py --url $mcpUrl"
Write-Host "Tear down when you're done: ./deploy.ps1 -ResourceGroup $ResourceGroup -Teardown"
