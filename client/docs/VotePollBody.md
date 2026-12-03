# VotePollBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**option_id** | **str** |  | 

## Example

```python
from client.models.vote_poll_body import VotePollBody

# TODO update the JSON string below
json = "{}"
# create an instance of VotePollBody from a JSON string
vote_poll_body_instance = VotePollBody.from_json(json)
# print the JSON string representation of the object
print(VotePollBody.to_json())

# convert the object into a dict
vote_poll_body_dict = vote_poll_body_instance.to_dict()
# create an instance of VotePollBody from a dict
vote_poll_body_from_dict = VotePollBody.from_dict(vote_poll_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


