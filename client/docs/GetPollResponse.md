# GetPollResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**poll** | [**CommentPoll**](CommentPoll.md) |  | 

## Example

```python
from client.models.get_poll_response import GetPollResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetPollResponse from a JSON string
get_poll_response_instance = GetPollResponse.from_json(json)
# print the JSON string representation of the object
print(GetPollResponse.to_json())

# convert the object into a dict
get_poll_response_dict = get_poll_response_instance.to_dict()
# create an instance of GetPollResponse from a dict
get_poll_response_from_dict = GetPollResponse.from_dict(get_poll_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


