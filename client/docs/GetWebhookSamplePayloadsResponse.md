# GetWebhookSamplePayloadsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**payloads** | [**List[WebhookComment]**](WebhookComment.md) |  | 

## Example

```python
from client.models.get_webhook_sample_payloads_response import GetWebhookSamplePayloadsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetWebhookSamplePayloadsResponse from a JSON string
get_webhook_sample_payloads_response_instance = GetWebhookSamplePayloadsResponse.from_json(json)
# print the JSON string representation of the object
print(GetWebhookSamplePayloadsResponse.to_json())

# convert the object into a dict
get_webhook_sample_payloads_response_dict = get_webhook_sample_payloads_response_instance.to_dict()
# create an instance of GetWebhookSamplePayloadsResponse from a dict
get_webhook_sample_payloads_response_from_dict = GetWebhookSamplePayloadsResponse.from_dict(get_webhook_sample_payloads_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


