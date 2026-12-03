# APIUserBadge


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**user_id** | **str** |  | 
**badge_id** | **str** |  | 
**from_tenant_id** | **str** |  | 
**created_at** | **int** |  | [optional] 
**received_at** | **int** |  | [optional] 
**type** | **int** |  | 
**threshold** | **int** |  | [optional] 
**description** | **str** |  | [optional] 
**display_label** | **str** |  | [optional] 
**display_src** | **str** |  | [optional] 
**background_color** | **str** |  | [optional] 
**border_color** | **str** |  | [optional] 
**text_color** | **str** |  | [optional] 
**css_class** | **str** |  | [optional] 
**veteran_user_threshold_millis** | **int** |  | [optional] 
**displayed_on_comments** | **bool** |  | [optional] 
**order** | **int** |  | [optional] 

## Example

```python
from client.models.api_user_badge import APIUserBadge

# TODO update the JSON string below
json = "{}"
# create an instance of APIUserBadge from a JSON string
api_user_badge_instance = APIUserBadge.from_json(json)
# print the JSON string representation of the object
print(APIUserBadge.to_json())

# convert the object into a dict
api_user_badge_dict = api_user_badge_instance.to_dict()
# create an instance of APIUserBadge from a dict
api_user_badge_from_dict = APIUserBadge.from_dict(api_user_badge_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


