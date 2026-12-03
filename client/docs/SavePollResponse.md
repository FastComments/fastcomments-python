# SavePollResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**poll** | [**CommentPoll**](CommentPoll.md) |  | 

## Example

```python
from client.models.save_poll_response import SavePollResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SavePollResponse from a JSON string
save_poll_response_instance = SavePollResponse.from_json(json)
# print the JSON string representation of the object
print(SavePollResponse.to_json())

# convert the object into a dict
save_poll_response_dict = save_poll_response_instance.to_dict()
# create an instance of SavePollResponse from a dict
save_poll_response_from_dict = SavePollResponse.from_dict(save_poll_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


