# ModerationTenantBadge


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**replaces_badge_id** | **str** |  | [optional] 
**is_awaiting_deletion** | **bool** |  | [optional] 
**is_awaiting_reprocess** | **bool** |  | [optional] 
**veteran_user_threshold_millis** | **int** |  | [optional] 
**css_class** | **str** |  | [optional] 
**text_color** | **str** |  | [optional] 
**border_color** | **str** |  | [optional] 
**background_color** | **str** |  | [optional] 
**display_src** | **str** |  | [optional] 
**display_label** | **str** |  | 
**description** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**uses** | **float** |  | [optional] 
**threshold** | **float** |  | [optional] 
**type** | **float** |  | 
**url_id** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**created_by_user_id** | **str** |  | [optional] 
**tenant_id** | **str** |  | 
**id** | **str** |  | 

## Example

```python
from client.models.moderation_tenant_badge import ModerationTenantBadge

# TODO update the JSON string below
json = "{}"
# create an instance of ModerationTenantBadge from a JSON string
moderation_tenant_badge_instance = ModerationTenantBadge.from_json(json)
# print the JSON string representation of the object
print(ModerationTenantBadge.to_json())

# convert the object into a dict
moderation_tenant_badge_dict = moderation_tenant_badge_instance.to_dict()
# create an instance of ModerationTenantBadge from a dict
moderation_tenant_badge_from_dict = ModerationTenantBadge.from_dict(moderation_tenant_badge_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


