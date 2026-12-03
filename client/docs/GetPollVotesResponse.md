# GetPollVotesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**poll_votes** | [**List[PublicPollVote]**](PublicPollVote.md) |  | 

## Example

```python
from client.models.get_poll_votes_response import GetPollVotesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetPollVotesResponse from a JSON string
get_poll_votes_response_instance = GetPollVotesResponse.from_json(json)
# print the JSON string representation of the object
print(GetPollVotesResponse.to_json())

# convert the object into a dict
get_poll_votes_response_dict = get_poll_votes_response_instance.to_dict()
# create an instance of GetPollVotesResponse from a dict
get_poll_votes_response_from_dict = GetPollVotesResponse.from_dict(get_poll_votes_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


