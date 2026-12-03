# APIQuestionResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**tenant_id** | **str** |  | 
**url_id** | **str** |  | [optional] 
**anon_user_id** | **str** |  | [optional] 
**user_id** | **str** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**value** | **int** | The answer. For multi-choice questions this is the number of selected options and the options are in values. | [optional] 
**values** | **List[float]** | Selected option indexes, multi-choice questions only. | [optional] 
**comment_id** | **str** |  | [optional] 
**question_id** | **str** |  | 
**meta** | [**List[MetaItem]**](MetaItem.md) |  | [optional] 

## Example

```python
from client.models.api_question_result import APIQuestionResult

# TODO update the JSON string below
json = "{}"
# create an instance of APIQuestionResult from a JSON string
api_question_result_instance = APIQuestionResult.from_json(json)
# print the JSON string representation of the object
print(APIQuestionResult.to_json())

# convert the object into a dict
api_question_result_dict = api_question_result_instance.to_dict()
# create an instance of APIQuestionResult from a dict
api_question_result_from_dict = APIQuestionResult.from_dict(api_question_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


