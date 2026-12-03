# GetPollVoterNamesSuccessResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**voters** | [**List[PollVoterEntry]**](PollVoterEntry.md) |  | 
**page** | **int** |  | 
**page_size** | **int** |  | 
**total** | **int** |  | 
**has_more** | **bool** |  | 

## Example

```python
from client.models.get_poll_voter_names_success_response import GetPollVoterNamesSuccessResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetPollVoterNamesSuccessResponse from a JSON string
get_poll_voter_names_success_response_instance = GetPollVoterNamesSuccessResponse.from_json(json)
# print the JSON string representation of the object
print(GetPollVoterNamesSuccessResponse.to_json())

# convert the object into a dict
get_poll_voter_names_success_response_dict = get_poll_voter_names_success_response_instance.to_dict()
# create an instance of GetPollVoterNamesSuccessResponse from a dict
get_poll_voter_names_success_response_from_dict = GetPollVoterNamesSuccessResponse.from_dict(get_poll_voter_names_success_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


