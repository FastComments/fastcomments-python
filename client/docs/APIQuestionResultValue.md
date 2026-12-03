# APIQuestionResultValue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**value** | **int** |  | 

## Example

```python
from client.models.api_question_result_value import APIQuestionResultValue

# TODO update the JSON string below
json = "{}"
# create an instance of APIQuestionResultValue from a JSON string
api_question_result_value_instance = APIQuestionResultValue.from_json(json)
# print the JSON string representation of the object
print(APIQuestionResultValue.to_json())

# convert the object into a dict
api_question_result_value_dict = api_question_result_value_instance.to_dict()
# create an instance of APIQuestionResultValue from a dict
api_question_result_value_from_dict = APIQuestionResultValue.from_dict(api_question_result_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


