# APIQuestionConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**tenant_id** | **str** |  | 
**name** | **str** |  | 
**question** | **str** |  | 
**help_text** | **str** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**created_by** | **str** |  | [optional] 
**used_count** | **float** |  | [optional] 
**last_used** | **datetime** |  | [optional] 
**type** | **str** | One of nps, slider, star, thumbs, choice, multi, emoji, scale. Answers: nps 0-10, slider min-max, star 1-numStars, thumbs 1 (up) or 0 (down), choice &#x3D; option index, multi &#x3D; option indexes (values), emoji/scale &#x3D; option index + 1. | 
**num_stars** | **float** |  | [optional] 
**min** | **float** |  | [optional] 
**max** | **float** |  | [optional] 
**default_value** | **float** |  | [optional] 
**label_negative** | **str** |  | [optional] 
**label_positive** | **str** |  | [optional] 
**custom_options** | [**List[APIQuestionConfigOption]**](APIQuestionConfigOption.md) | Option labels for choice, multi, emoji and scale questions. | [optional] 
**sub_question_ids** | **List[str]** |  | [optional] 
**always_show_sub_questions** | **bool** |  | [optional] 
**sub_question_conditions** | [**List[SubQuestionCondition]**](SubQuestionCondition.md) | Sub-questions listed here only show when this question&#39;s answer matches. Others always show. | [optional] 
**comment_box_condition** | [**QuestionCondition**](QuestionCondition.md) | When set, the comment box only shows when this question&#39;s answer matches. | [optional] 
**comment_box_prompt** | **str** | Placeholder for the comment box when commentBoxCondition reveals it. | [optional] 
**reporting_order** | **float** |  | [optional] 

## Example

```python
from client.models.api_question_config import APIQuestionConfig

# TODO update the JSON string below
json = "{}"
# create an instance of APIQuestionConfig from a JSON string
api_question_config_instance = APIQuestionConfig.from_json(json)
# print the JSON string representation of the object
print(APIQuestionConfig.to_json())

# convert the object into a dict
api_question_config_dict = api_question_config_instance.to_dict()
# create an instance of APIQuestionConfig from a dict
api_question_config_from_dict = APIQuestionConfig.from_dict(api_question_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


