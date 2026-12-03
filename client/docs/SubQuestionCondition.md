# SubQuestionCondition


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operator** | [**QuestionConditionOperator**](QuestionConditionOperator.md) |  | 
**value** | **float** |  | 
**sub_question_id** | **str** |  | 

## Example

```python
from client.models.sub_question_condition import SubQuestionCondition

# TODO update the JSON string below
json = "{}"
# create an instance of SubQuestionCondition from a JSON string
sub_question_condition_instance = SubQuestionCondition.from_json(json)
# print the JSON string representation of the object
print(SubQuestionCondition.to_json())

# convert the object into a dict
sub_question_condition_dict = sub_question_condition_instance.to_dict()
# create an instance of SubQuestionCondition from a dict
sub_question_condition_from_dict = SubQuestionCondition.from_dict(sub_question_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


