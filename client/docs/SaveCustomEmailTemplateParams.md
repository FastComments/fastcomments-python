# SaveCustomEmailTemplateParams


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**view_template** | [**SaveCustomEmailTemplateData**](SaveCustomEmailTemplateData.md) |  | 

## Example

```python
from client.models.save_custom_email_template_params import SaveCustomEmailTemplateParams

# TODO update the JSON string below
json = "{}"
# create an instance of SaveCustomEmailTemplateParams from a JSON string
save_custom_email_template_params_instance = SaveCustomEmailTemplateParams.from_json(json)
# print the JSON string representation of the object
print(SaveCustomEmailTemplateParams.to_json())

# convert the object into a dict
save_custom_email_template_params_dict = save_custom_email_template_params_instance.to_dict()
# create an instance of SaveCustomEmailTemplateParams from a dict
save_custom_email_template_params_from_dict = SaveCustomEmailTemplateParams.from_dict(save_custom_email_template_params_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


