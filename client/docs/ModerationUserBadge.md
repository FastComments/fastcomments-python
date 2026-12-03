# ModerationUserBadge


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**order** | **int** |  | [optional] 
**displayed_on_comments** | **bool** |  | [optional] 
**url_id** | **str** |  | [optional] 
**css_class** | **str** |  | [optional] 
**text_color** | **str** |  | [optional] 
**border_color** | **str** |  | [optional] 
**background_color** | **str** |  | [optional] 
**display_src** | **str** |  | [optional] 
**display_label** | **str** |  | 
**description** | **str** |  | [optional] 
**veteran_user_threshold_millis** | **int** |  | [optional] 
**threshold** | **int** |  | [optional] 
**received_at** | **datetime** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**type** | **int** |  | 
**from_tenant_id** | **str** |  | 
**badge_id** | **str** |  | 
**user_id** | **str** |  | 
**id** | **str** |  | 

## Example

```python
from client.models.moderation_user_badge import ModerationUserBadge

# TODO update the JSON string below
json = "{}"
# create an instance of ModerationUserBadge from a JSON string
moderation_user_badge_instance = ModerationUserBadge.from_json(json)
# print the JSON string representation of the object
print(ModerationUserBadge.to_json())

# convert the object into a dict
moderation_user_badge_dict = moderation_user_badge_instance.to_dict()
# create an instance of ModerationUserBadge from a dict
moderation_user_badge_from_dict = ModerationUserBadge.from_dict(moderation_user_badge_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


