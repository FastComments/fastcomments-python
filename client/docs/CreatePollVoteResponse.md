# CreatePollVoteResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**poll_vote** | [**PublicPollVote**](PublicPollVote.md) |  | 
**poll** | [**CommentPoll**](CommentPoll.md) |  | 

## Example

```python
from client.models.create_poll_vote_response import CreatePollVoteResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CreatePollVoteResponse from a JSON string
create_poll_vote_response_instance = CreatePollVoteResponse.from_json(json)
# print the JSON string representation of the object
print(CreatePollVoteResponse.to_json())

# convert the object into a dict
create_poll_vote_response_dict = create_poll_vote_response_instance.to_dict()
# create an instance of CreatePollVoteResponse from a dict
create_poll_vote_response_from_dict = CreatePollVoteResponse.from_dict(create_poll_vote_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


