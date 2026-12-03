# CommentPollOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**label** | **str** |  | 
**votes** | **int** |  | 

## Example

```python
from client.models.comment_poll_option import CommentPollOption

# TODO update the JSON string below
json = "{}"
# create an instance of CommentPollOption from a JSON string
comment_poll_option_instance = CommentPollOption.from_json(json)
# print the JSON string representation of the object
print(CommentPollOption.to_json())

# convert the object into a dict
comment_poll_option_dict = comment_poll_option_instance.to_dict()
# create an instance of CommentPollOption from a dict
comment_poll_option_from_dict = CommentPollOption.from_dict(comment_poll_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


