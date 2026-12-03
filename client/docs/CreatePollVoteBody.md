# CreatePollVoteBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comment_id** | **str** |  | 
**option_id** | **str** |  | 
**user_id** | **str** |  | [optional] 
**anon_user_id** | **str** |  | [optional] 
**ip** | **str** |  | [optional] 

## Example

```python
from client.models.create_poll_vote_body import CreatePollVoteBody

# TODO update the JSON string below
json = "{}"
# create an instance of CreatePollVoteBody from a JSON string
create_poll_vote_body_instance = CreatePollVoteBody.from_json(json)
# print the JSON string representation of the object
print(CreatePollVoteBody.to_json())

# convert the object into a dict
create_poll_vote_body_dict = create_poll_vote_body_instance.to_dict()
# create an instance of CreatePollVoteBody from a dict
create_poll_vote_body_from_dict = CreatePollVoteBody.from_dict(create_poll_vote_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


