# DeletePollVoteResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**poll** | [**CommentPoll**](CommentPoll.md) |  | 

## Example

```python
from client.models.delete_poll_vote_response import DeletePollVoteResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DeletePollVoteResponse from a JSON string
delete_poll_vote_response_instance = DeletePollVoteResponse.from_json(json)
# print the JSON string representation of the object
print(DeletePollVoteResponse.to_json())

# convert the object into a dict
delete_poll_vote_response_dict = delete_poll_vote_response_instance.to_dict()
# create an instance of DeletePollVoteResponse from a dict
delete_poll_vote_response_from_dict = DeletePollVoteResponse.from_dict(delete_poll_vote_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


