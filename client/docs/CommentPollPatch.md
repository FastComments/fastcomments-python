# CommentPollPatch


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**question** | **str** |  | [optional] 
**options** | [**List[CommentPollPatchOptionsInner]**](CommentPollPatchOptionsInner.md) |  | [optional] 
**closes_at** | **str** |  | [optional] 
**privacy** | **int** |  | [optional] 
**require_vote_to_see_results** | **bool** |  | [optional] 

## Example

```python
from client.models.comment_poll_patch import CommentPollPatch

# TODO update the JSON string below
json = "{}"
# create an instance of CommentPollPatch from a JSON string
comment_poll_patch_instance = CommentPollPatch.from_json(json)
# print the JSON string representation of the object
print(CommentPollPatch.to_json())

# convert the object into a dict
comment_poll_patch_dict = comment_poll_patch_instance.to_dict()
# create an instance of CommentPollPatch from a dict
comment_poll_patch_from_dict = CommentPollPatch.from_dict(comment_poll_patch_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


