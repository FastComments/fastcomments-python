# CommentPoll

A poll attached to a comment. Vote counts are denormalized here; individual votes live in PollVote.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**question** | **str** |  | 
**options** | [**List[CommentPollOption]**](CommentPollOption.md) |  | 
**total_votes** | **int** |  | 
**closes_at** | **datetime** |  | [optional] 
**privacy** | [**PollPrivacy**](PollPrivacy.md) |  | [optional] 
**require_vote_to_see_results** | **bool** |  | [optional] 

## Example

```python
from client.models.comment_poll import CommentPoll

# TODO update the JSON string below
json = "{}"
# create an instance of CommentPoll from a JSON string
comment_poll_instance = CommentPoll.from_json(json)
# print the JSON string representation of the object
print(CommentPoll.to_json())

# convert the object into a dict
comment_poll_dict = comment_poll_instance.to_dict()
# create an instance of CommentPoll from a dict
comment_poll_from_dict = CommentPoll.from_dict(comment_poll_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


