# APIModerator


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**tenant_id** | **str** |  | 
**name** | **str** |  | [optional] 
**user_id** | **str** |  | [optional] 
**accepted_invite** | **bool** |  | [optional] 
**email** | **str** |  | [optional] 
**mark_reviewed_count** | **float** |  | [optional] 
**deleted_count** | **float** |  | [optional] 
**marked_spam_count** | **float** |  | [optional] 
**approved_count** | **float** |  | [optional] 
**edited_count** | **float** |  | [optional] 
**banned_count** | **float** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**moderation_group_ids** | **List[str]** |  | [optional] 

## Example

```python
from client.models.api_moderator import APIModerator

# TODO update the JSON string below
json = "{}"
# create an instance of APIModerator from a JSON string
api_moderator_instance = APIModerator.from_json(json)
# print the JSON string representation of the object
print(APIModerator.to_json())

# convert the object into a dict
api_moderator_dict = api_moderator_instance.to_dict()
# create an instance of APIModerator from a dict
api_moderator_from_dict = APIModerator.from_dict(api_moderator_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


