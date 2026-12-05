// UNVERIFIED: compiles and lints with Bicep CLI 0.49.2, but was never deployed. It creates billable resources.
// Optional elective: two-replicas/README.md explains the budget, the measurement, and the teardown.
targetScope = 'resourceGroup'

@description('Azure region for every resource.')
param location string = resourceGroup().location

@description('Container app name. Also used for log queries.')
param appName string = 'two-replicas'

@description('Existing Azure Container Registry in this resource group that holds the image.')
param acrName string

@description('Image reference, for example <registry>.azurecr.io/two-replicas:v1.')
param image string

@secure()
@description('JSON map of random bearer tokens (32+ characters) to principal names. Never use the local fixture tokens.')
param tokensJson string

@minValue(0)
@description('0 lets the app scale to zero, so idle time has no usage charge. Raise it only while you measure.')
param minReplicas int = 0

@minValue(1)
@maxValue(2)
@description('Hard ceiling on replicas. Two is enough to prove scale-out.')
param maxReplicas int = 2

@minValue(1)
@description('Log Analytics daily ingestion cap in GB. Ingestion stops for the day when it is reached.')
param logDailyQuotaGb int = 1

@minValue(1)
@description('Monthly budget amount in your billing currency. Required: pick a number you are willing to spend.')
param budgetAmount int

@minLength(1)
@description('Email addresses that receive budget alerts.')
param budgetContactEmails array

@description('First day of the budget period. Must be the first of a month.')
param budgetStartDate string = utcNow('yyyy-MM-01')

var acrPullRoleId = '7f951dda-4ed3-4680-a7ca-43fe172d538d'
var suffix = uniqueString(resourceGroup().id)

resource registry 'Microsoft.ContainerRegistry/registries@2023-07-01' existing = {
  name: acrName
}

resource logs 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
  name: 'log-${appName}-${suffix}'
  location: location
  properties: {
    sku: { name: 'PerGB2018' }
    retentionInDays: 30
    workspaceCapping: { dailyQuotaGb: logDailyQuotaGb }
  }
}

resource storage 'Microsoft.Storage/storageAccounts@2023-05-01' = {
  name: 'tworep${suffix}'
  location: location
  kind: 'StorageV2'
  sku: { name: 'Standard_LRS' }
  properties: {
    minimumTlsVersion: 'TLS1_2'
    allowBlobPublicAccess: false
    supportsHttpsTrafficOnly: true
  }
}

resource fileService 'Microsoft.Storage/storageAccounts/fileServices@2023-05-01' = {
  parent: storage
  name: 'default'
}

resource share 'Microsoft.Storage/storageAccounts/fileServices/shares@2023-05-01' = {
  parent: fileService
  name: 'baskets'
  properties: { shareQuota: 1 }
}

resource environment 'Microsoft.App/managedEnvironments@2024-03-01' = {
  name: 'env-${appName}-${suffix}'
  location: location
  properties: {
    appLogsConfiguration: {
      destination: 'log-analytics'
      logAnalyticsConfiguration: {
        customerId: logs.properties.customerId
        sharedKey: logs.listKeys().primarySharedKey
      }
    }
  }
}

// Teaching fixture only: SQLite over an SMB share is low-concurrency. Use a managed database in production.
resource basketStore 'Microsoft.App/managedEnvironments/storages@2024-03-01' = {
  parent: environment
  name: 'baskets'
  properties: {
    azureFile: {
      accountName: storage.name
      accountKey: storage.listKeys().keys[0].value
      shareName: share.name
      accessMode: 'ReadWrite'
    }
  }
}

resource pullIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'id-${appName}-${suffix}'
  location: location
}

resource acrPull 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(registry.id, pullIdentity.id, acrPullRoleId)
  scope: registry
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', acrPullRoleId)
    principalId: pullIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}

resource app 'Microsoft.App/containerApps@2024-03-01' = {
  name: appName
  location: location
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: { '${pullIdentity.id}': {} }
  }
  dependsOn: [ acrPull ]
  properties: {
    environmentId: environment.id
    configuration: {
      activeRevisionsMode: 'Single'
      ingress: {
        external: true
        targetPort: 8000
        transport: 'http'
        allowInsecure: false
        // No sticky sessions: any replica can serve any request because state lives in the store.
        stickySessions: { affinity: 'none' }
      }
      registries: [ { server: registry.properties.loginServer, identity: pullIdentity.id } ]
      secrets: [ { name: 'tokens-json', value: tokensJson } ]
    }
    template: {
      containers: [
        {
          name: 'replica'
          image: image
          resources: { cpu: json('0.25'), memory: '0.5Gi' }
          env: [
            { name: 'TWO_REPLICAS_TOKENS_JSON', secretRef: 'tokens-json' }
            { name: 'TWO_REPLICAS_ALLOWED_HOSTS', value: '${appName}.${environment.properties.defaultDomain}' }
          ]
          probes: [
            { type: 'Startup', httpGet: { path: '/healthz', port: 8000 }, periodSeconds: 2, failureThreshold: 30 }
            { type: 'Readiness', httpGet: { path: '/healthz', port: 8000 }, periodSeconds: 10 }
            { type: 'Liveness', httpGet: { path: '/healthz', port: 8000 }, periodSeconds: 30 }
          ]
          volumeMounts: [ { volumeName: 'store', mountPath: '/data' } ]
        }
      ]
      scale: {
        minReplicas: minReplicas
        maxReplicas: maxReplicas
        rules: [ { name: 'http', http: { metadata: { concurrentRequests: '10' } } } ]
      }
      volumes: [ { name: 'store', storageType: 'AzureFile', storageName: basketStore.name } ]
    }
  }
}

// A budget alerts you; it doesn't stop spending. Cost data can lag by 8 to 24 hours.
resource budget 'Microsoft.Consumption/budgets@2023-11-01' = {
  name: 'budget-${appName}'
  properties: {
    category: 'Cost'
    amount: budgetAmount
    timeGrain: 'Monthly'
    timePeriod: { startDate: budgetStartDate }
    notifications: {
      actual50: {
        enabled: true
        operator: 'GreaterThanOrEqualTo'
        threshold: 50
        thresholdType: 'Actual'
        contactEmails: budgetContactEmails
      }
      actual90: {
        enabled: true
        operator: 'GreaterThanOrEqualTo'
        threshold: 90
        thresholdType: 'Actual'
        contactEmails: budgetContactEmails
      }
      forecast100: {
        enabled: true
        operator: 'GreaterThanOrEqualTo'
        threshold: 100
        thresholdType: 'Forecasted'
        contactEmails: budgetContactEmails
      }
    }
  }
}

output mcpUrl string = 'https://${app.properties.configuration.ingress.fqdn}/mcp'
output logAnalyticsWorkspaceId string = logs.properties.customerId
