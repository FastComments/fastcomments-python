# PublicWebhook


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**url** | **str** |  | 
**event** | [**WebhookEventName**](WebhookEventName.md) |  | 
**domain** | **str** |  | 
**method** | [**WebhookHTTPMethod**](WebhookHTTPMethod.md) |  | 
**source** | [**WebhookSource**](WebhookSource.md) |  | 
**enabled** | **bool** |  | 
**created_at** | **datetime** |  | 
**last_success_at** | **datetime** |  | [optional] 
**last_failure_at** | **datetime** |  | [optional] 
**failing_since** | **datetime** |  | [optional] 
**disabled_at** | **datetime** |  | [optional] 
**disabled_reason** | **str** |  | [optional] 

## Example

```python
from client.models.public_webhook import PublicWebhook

# TODO update the JSON string below
json = "{}"
# create an instance of PublicWebhook from a JSON string
public_webhook_instance = PublicWebhook.from_json(json)
# print the JSON string representation of the object
print(PublicWebhook.to_json())

# convert the object into a dict
public_webhook_dict = public_webhook_instance.to_dict()
# create an instance of PublicWebhook from a dict
public_webhook_from_dict = PublicWebhook.from_dict(public_webhook_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


