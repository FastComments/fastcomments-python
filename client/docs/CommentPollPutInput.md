# CommentPollPutInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**question** | **str** |  | 
**options** | [**List[CommentPollOptionInput]**](CommentPollOptionInput.md) |  | 
**closes_at** | **str** |  | [optional] 
**privacy** | **int** |  | [optional] 
**require_vote_to_see_results** | **bool** |  | [optional] 

## Example

```python
from client.models.comment_poll_put_input import CommentPollPutInput

# TODO update the JSON string below
json = "{}"
# create an instance of CommentPollPutInput from a JSON string
comment_poll_put_input_instance = CommentPollPutInput.from_json(json)
# print the JSON string representation of the object
print(CommentPollPutInput.to_json())

# convert the object into a dict
comment_poll_put_input_dict = comment_poll_put_input_instance.to_dict()
# create an instance of CommentPollPutInput from a dict
comment_poll_put_input_from_dict = CommentPollPutInput.from_dict(comment_poll_put_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


