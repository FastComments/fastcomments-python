# CreateWebhookParams


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | Where events are delivered. Must be http(s). | 
**event** | [**WebhookEventName**](WebhookEventName.md) |  | 
**domain** | **str** | A domain from your account configuration, or &#39;*&#39; (the default) for every domain. | [optional] 
**method** | [**WebhookHTTPMethod**](WebhookHTTPMethod.md) |  | [optional] 

## Example

```python
from client.models.create_webhook_params import CreateWebhookParams

# TODO update the JSON string below
json = "{}"
# create an instance of CreateWebhookParams from a JSON string
create_webhook_params_instance = CreateWebhookParams.from_json(json)
# print the JSON string representation of the object
print(CreateWebhookParams.to_json())

# convert the object into a dict
create_webhook_params_dict = create_webhook_params_instance.to_dict()
# create an instance of CreateWebhookParams from a dict
create_webhook_params_from_dict = CreateWebhookParams.from_dict(create_webhook_params_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


