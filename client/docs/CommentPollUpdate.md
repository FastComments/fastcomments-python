# CommentPollUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**options** | [**List[CommentPollOption]**](CommentPollOption.md) |  | 
**total_votes** | **int** |  | 
**closes_at** | **datetime** |  | [optional] 

## Example

```python
from client.models.comment_poll_update import CommentPollUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of CommentPollUpdate from a JSON string
comment_poll_update_instance = CommentPollUpdate.from_json(json)
# print the JSON string representation of the object
print(CommentPollUpdate.to_json())

# convert the object into a dict
comment_poll_update_dict = comment_poll_update_instance.to_dict()
# create an instance of CommentPollUpdate from a dict
comment_poll_update_from_dict = CommentPollUpdate.from_dict(comment_poll_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


