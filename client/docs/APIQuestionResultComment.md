# APIQuestionResultComment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**commenter_name** | **str** |  | [optional] 
**user_id** | **str** |  | [optional] 
**var_date** | **datetime** |  | [optional] 
**comment_html** | **str** |  | [optional] 

## Example

```python
from client.models.api_question_result_comment import APIQuestionResultComment

# TODO update the JSON string below
json = "{}"
# create an instance of APIQuestionResultComment from a JSON string
api_question_result_comment_instance = APIQuestionResultComment.from_json(json)
# print the JSON string representation of the object
print(APIQuestionResultComment.to_json())

# convert the object into a dict
api_question_result_comment_dict = api_question_result_comment_instance.to_dict()
# create an instance of APIQuestionResultComment from a dict
api_question_result_comment_from_dict = APIQuestionResultComment.from_dict(api_question_result_comment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


