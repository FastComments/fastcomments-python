# APIQuestionResultWithComment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comment** | [**APIQuestionResultComment**](APIQuestionResultComment.md) | Null when the comment was deleted. | [optional] 
**result** | [**APIQuestionResultValue**](APIQuestionResultValue.md) |  | 

## Example

```python
from client.models.api_question_result_with_comment import APIQuestionResultWithComment

# TODO update the JSON string below
json = "{}"
# create an instance of APIQuestionResultWithComment from a JSON string
api_question_result_with_comment_instance = APIQuestionResultWithComment.from_json(json)
# print the JSON string representation of the object
print(APIQuestionResultWithComment.to_json())

# convert the object into a dict
api_question_result_with_comment_dict = api_question_result_with_comment_instance.to_dict()
# create an instance of APIQuestionResultWithComment from a dict
api_question_result_with_comment_from_dict = APIQuestionResultWithComment.from_dict(api_question_result_with_comment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


