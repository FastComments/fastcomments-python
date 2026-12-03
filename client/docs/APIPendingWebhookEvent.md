# APIPendingWebhookEvent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**comment_id** | **str** |  | 
**comment** | [**APIPendingWebhookEventComment**](APIPendingWebhookEventComment.md) | The comment as it was when the event was created. | [optional] 
**external_id** | **str** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**tenant_id** | **str** |  | 
**attempt_count** | **float** |  | 
**next_attempt_at** | **datetime** |  | [optional] 
**event_type** | **float** |  | 
**type** | **float** |  | 
**domain** | **str** |  | [optional] 
**last_error** | **object** |  | [optional] 
**webhook_id** | **str** |  | [optional] 

## Example

```python
from client.models.api_pending_webhook_event import APIPendingWebhookEvent

# TODO update the JSON string below
json = "{}"
# create an instance of APIPendingWebhookEvent from a JSON string
api_pending_webhook_event_instance = APIPendingWebhookEvent.from_json(json)
# print the JSON string representation of the object
print(APIPendingWebhookEvent.to_json())

# convert the object into a dict
api_pending_webhook_event_dict = api_pending_webhook_event_instance.to_dict()
# create an instance of APIPendingWebhookEvent from a dict
api_pending_webhook_event_from_dict = APIPendingWebhookEvent.from_dict(api_pending_webhook_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


