# APIQuestionConfigOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**image_src** | **str** |  | [optional] 

## Example

```python
from client.models.api_question_config_option import APIQuestionConfigOption

# TODO update the JSON string below
json = "{}"
# create an instance of APIQuestionConfigOption from a JSON string
api_question_config_option_instance = APIQuestionConfigOption.from_json(json)
# print the JSON string representation of the object
print(APIQuestionConfigOption.to_json())

# convert the object into a dict
api_question_config_option_dict = api_question_config_option_instance.to_dict()
# create an instance of APIQuestionConfigOption from a dict
api_question_config_option_from_dict = APIQuestionConfigOption.from_dict(api_question_config_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


