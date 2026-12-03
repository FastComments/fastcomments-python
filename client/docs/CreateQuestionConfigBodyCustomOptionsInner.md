# CreateQuestionConfigBodyCustomOptionsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**image_src** | **str** |  | 
**name** | **str** |  | 

## Example

```python
from client.models.create_question_config_body_custom_options_inner import CreateQuestionConfigBodyCustomOptionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of CreateQuestionConfigBodyCustomOptionsInner from a JSON string
create_question_config_body_custom_options_inner_instance = CreateQuestionConfigBodyCustomOptionsInner.from_json(json)
# print the JSON string representation of the object
print(CreateQuestionConfigBodyCustomOptionsInner.to_json())

# convert the object into a dict
create_question_config_body_custom_options_inner_dict = create_question_config_body_custom_options_inner_instance.to_dict()
# create an instance of CreateQuestionConfigBodyCustomOptionsInner from a dict
create_question_config_body_custom_options_inner_from_dict = CreateQuestionConfigBodyCustomOptionsInner.from_dict(create_question_config_body_custom_options_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


