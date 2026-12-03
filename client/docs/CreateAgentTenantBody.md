# CreateAgentTenantBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Display name for the account. Defaults to the first domain. | [optional] 
**domains** | **List[str]** | Domains the comment widget will be embedded on, e.g. [\&quot;example.com\&quot;]. At most 5. | [optional] 
**agent** | **str** | Free-form identifier of the agent making the request, e.g. \&quot;claude-code\&quot;. | [optional] 

## Example

```python
from client.models.create_agent_tenant_body import CreateAgentTenantBody

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAgentTenantBody from a JSON string
create_agent_tenant_body_instance = CreateAgentTenantBody.from_json(json)
# print the JSON string representation of the object
print(CreateAgentTenantBody.to_json())

# convert the object into a dict
create_agent_tenant_body_dict = create_agent_tenant_body_instance.to_dict()
# create an instance of CreateAgentTenantBody from a dict
create_agent_tenant_body_from_dict = CreateAgentTenantBody.from_dict(create_agent_tenant_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


