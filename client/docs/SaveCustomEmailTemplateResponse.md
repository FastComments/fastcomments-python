# SaveCustomEmailTemplateResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**id** | **str** | Set when a template was created. | [optional] 

## Example

```python
from client.models.save_custom_email_template_response import SaveCustomEmailTemplateResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SaveCustomEmailTemplateResponse from a JSON string
save_custom_email_template_response_instance = SaveCustomEmailTemplateResponse.from_json(json)
# print the JSON string representation of the object
print(SaveCustomEmailTemplateResponse.to_json())

# convert the object into a dict
save_custom_email_template_response_dict = save_custom_email_template_response_instance.to_dict()
# create an instance of SaveCustomEmailTemplateResponse from a dict
save_custom_email_template_response_from_dict = SaveCustomEmailTemplateResponse.from_dict(save_custom_email_template_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


