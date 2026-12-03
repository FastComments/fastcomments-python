# CommentPollOptionInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**label** | **str** |  | 

## Example

```python
from client.models.comment_poll_option_input import CommentPollOptionInput

# TODO update the JSON string below
json = "{}"
# create an instance of CommentPollOptionInput from a JSON string
comment_poll_option_input_instance = CommentPollOptionInput.from_json(json)
# print the JSON string representation of the object
print(CommentPollOptionInput.to_json())

# convert the object into a dict
comment_poll_option_input_dict = comment_poll_option_input_instance.to_dict()
# create an instance of CommentPollOptionInput from a dict
comment_poll_option_input_from_dict = CommentPollOptionInput.from_dict(comment_poll_option_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


