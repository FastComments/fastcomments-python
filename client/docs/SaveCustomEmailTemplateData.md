# SaveCustomEmailTemplateData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | \&quot;new\&quot; to create. | 
**email_template_id** | **str** |  | 
**display_name** | **str** |  | 
**domain** | **str** |  | [optional] 
**ejs** | **str** |  | 
**translation_overrides_by_locale** | **Dict[str, Dict[str, str]]** | Construct a type with a set of properties K of type T | [optional] 
**test_data** | **object** |  | [optional] 
**verified_redirect_url** | **str** |  | [optional] 

## Example

```python
from client.models.save_custom_email_template_data import SaveCustomEmailTemplateData

# TODO update the JSON string below
json = "{}"
# create an instance of SaveCustomEmailTemplateData from a JSON string
save_custom_email_template_data_instance = SaveCustomEmailTemplateData.from_json(json)
# print the JSON string representation of the object
print(SaveCustomEmailTemplateData.to_json())

# convert the object into a dict
save_custom_email_template_data_dict = save_custom_email_template_data_instance.to_dict()
# create an instance of SaveCustomEmailTemplateData from a dict
save_custom_email_template_data_from_dict = SaveCustomEmailTemplateData.from_dict(save_custom_email_template_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


