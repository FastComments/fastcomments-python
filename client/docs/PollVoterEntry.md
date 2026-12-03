# PollVoterEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**option_label** | **str** |  | 

## Example

```python
from client.models.poll_voter_entry import PollVoterEntry

# TODO update the JSON string below
json = "{}"
# create an instance of PollVoterEntry from a JSON string
poll_voter_entry_instance = PollVoterEntry.from_json(json)
# print the JSON string representation of the object
print(PollVoterEntry.to_json())

# convert the object into a dict
poll_voter_entry_dict = poll_voter_entry_instance.to_dict()
# create an instance of PollVoterEntry from a dict
poll_voter_entry_from_dict = PollVoterEntry.from_dict(poll_voter_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


