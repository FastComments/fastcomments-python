# GetPollVoteResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**poll_vote** | [**PublicPollVote**](PublicPollVote.md) |  | 

## Example

```python
from client.models.get_poll_vote_response import GetPollVoteResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetPollVoteResponse from a JSON string
get_poll_vote_response_instance = GetPollVoteResponse.from_json(json)
# print the JSON string representation of the object
print(GetPollVoteResponse.to_json())

# convert the object into a dict
get_poll_vote_response_dict = get_poll_vote_response_instance.to_dict()
# create an instance of GetPollVoteResponse from a dict
get_poll_vote_response_from_dict = GetPollVoteResponse.from_dict(get_poll_vote_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


