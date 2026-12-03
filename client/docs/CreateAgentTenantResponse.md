# CreateAgentTenantResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**tenant_id** | **str** | Pass as tenantId on every API and MCP call. | 
**api_key** | **str** | Full-access key for this tenant. Works immediately. Keep it secret. | 
**claim_url** | **str** | Give this to the human. Opening it while logged in attaches the tenant to their account. | 
**expires_at** | **str** | ISO date. The tenant and its key are deleted at this time unless claimed. | 
**api_base_url** | **str** |  | 
**mcp_url** | **str** |  | 

## Example

```python
from client.models.create_agent_tenant_response import CreateAgentTenantResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAgentTenantResponse from a JSON string
create_agent_tenant_response_instance = CreateAgentTenantResponse.from_json(json)
# print the JSON string representation of the object
print(CreateAgentTenantResponse.to_json())

# convert the object into a dict
create_agent_tenant_response_dict = create_agent_tenant_response_instance.to_dict()
# create an instance of CreateAgentTenantResponse from a dict
create_agent_tenant_response_from_dict = CreateAgentTenantResponse.from_dict(create_agent_tenant_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


