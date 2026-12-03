# VotePollResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**poll** | [**CommentPoll**](CommentPoll.md) |  | 
**my_poll_votes** | **List[str]** |  | 
**voter_id** | **str** |  | 

## Example

```python
from client.models.vote_poll_response import VotePollResponse

# TODO update the JSON string below
json = "{}"
# create an instance of VotePollResponse from a JSON string
vote_poll_response_instance = VotePollResponse.from_json(json)
# print the JSON string representation of the object
print(VotePollResponse.to_json())

# convert the object into a dict
vote_poll_response_dict = vote_poll_response_instance.to_dict()
# create an instance of VotePollResponse from a dict
vote_poll_response_from_dict = VotePollResponse.from_dict(vote_poll_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


