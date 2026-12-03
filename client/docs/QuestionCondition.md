# QuestionCondition

A rule evaluated against a question's answer. value is the score for nps/slider/star/emoji/scale, 1 or 0 for thumbs, and the option index for choice/multi.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operator** | [**QuestionConditionOperator**](QuestionConditionOperator.md) |  | 
**value** | **float** |  | 

## Example

```python
from client.models.question_condition import QuestionCondition

# TODO update the JSON string below
json = "{}"
# create an instance of QuestionCondition from a JSON string
question_condition_instance = QuestionCondition.from_json(json)
# print the JSON string representation of the object
print(QuestionCondition.to_json())

# convert the object into a dict
question_condition_dict = question_condition_instance.to_dict()
# create an instance of QuestionCondition from a dict
question_condition_from_dict = QuestionCondition.from_dict(question_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


