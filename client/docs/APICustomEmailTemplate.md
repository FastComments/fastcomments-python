# APICustomEmailTemplate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**tenant_id** | **str** |  | 
**email_template_id** | **str** |  | 
**display_name** | **str** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**updated_at** | **datetime** |  | [optional] 
**updated_by_user_id** | **str** |  | [optional] 
**domain** | **str** |  | [optional] 
**ejs** | **str** |  | [optional] 
**translation_overrides_by_locale** | **Dict[str, Dict[str, str]]** | Construct a type with a set of properties K of type T | [optional] 
**test_data** | **object** |  | [optional] 
**verified_redirect_url** | **str** | commenter-verify-post only: where the verify link sends the commenter instead of our success page. | [optional] 

## Example

```python
from client.models.api_custom_email_template import APICustomEmailTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of APICustomEmailTemplate from a JSON string
api_custom_email_template_instance = APICustomEmailTemplate.from_json(json)
# print the JSON string representation of the object
print(APICustomEmailTemplate.to_json())

# convert the object into a dict
api_custom_email_template_dict = api_custom_email_template_instance.to_dict()
# create an instance of APICustomEmailTemplate from a dict
api_custom_email_template_from_dict = APICustomEmailTemplate.from_dict(api_custom_email_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


