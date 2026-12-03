# APIQuestionResultsWithComments


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**results** | [**List[APIQuestionResultWithComment]**](APIQuestionResultWithComment.md) |  | 
**created_at** | **datetime** |  | 

## Example

```python
from client.models.api_question_results_with_comments import APIQuestionResultsWithComments

# TODO update the JSON string below
json = "{}"
# create an instance of APIQuestionResultsWithComments from a JSON string
api_question_results_with_comments_instance = APIQuestionResultsWithComments.from_json(json)
# print the JSON string representation of the object
print(APIQuestionResultsWithComments.to_json())

# convert the object into a dict
api_question_results_with_comments_dict = api_question_results_with_comments_instance.to_dict()
# create an instance of APIQuestionResultsWithComments from a dict
api_question_results_with_comments_from_dict = APIQuestionResultsWithComments.from_dict(api_question_results_with_comments_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


