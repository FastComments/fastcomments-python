# PublicPollVote

A single vote cast on a comment's poll.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**tenant_id** | **str** |  | 
**comment_id** | **str** |  | 
**url_id** | **str** |  | 
**voter_id** | **str** |  | 
**option_id** | **str** |  | 
**created_at** | **datetime** |  | 
**updated_at** | **datetime** |  | [optional] 

## Example

```python
from client.models.public_poll_vote import PublicPollVote

# TODO update the JSON string below
json = "{}"
# create an instance of PublicPollVote from a JSON string
public_poll_vote_instance = PublicPollVote.from_json(json)
# print the JSON string representation of the object
print(PublicPollVote.to_json())

# convert the object into a dict
public_poll_vote_dict = public_poll_vote_instance.to_dict()
# create an instance of PublicPollVote from a dict
public_poll_vote_from_dict = PublicPollVote.from_dict(public_poll_vote_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


