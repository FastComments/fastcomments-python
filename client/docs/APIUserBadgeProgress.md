# APIUserBadgeProgress


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**tenant_id** | **str** |  | 
**user_id** | **str** |  | 
**first_comment_id** | **str** |  | [optional] 
**first_comment_date** | **int** |  | [optional] 
**auto_trust_factor** | **float** |  | [optional] 
**manual_trust_factor** | **float** |  | [optional] 
**progress** | **Dict[str, float]** | Construct a type with a set of properties K of type T | [optional] 

## Example

```python
from client.models.api_user_badge_progress import APIUserBadgeProgress

# TODO update the JSON string below
json = "{}"
# create an instance of APIUserBadgeProgress from a JSON string
api_user_badge_progress_instance = APIUserBadgeProgress.from_json(json)
# print the JSON string representation of the object
print(APIUserBadgeProgress.to_json())

# convert the object into a dict
api_user_badge_progress_dict = api_user_badge_progress_instance.to_dict()
# create an instance of APIUserBadgeProgress from a dict
api_user_badge_progress_from_dict = APIUserBadgeProgress.from_dict(api_user_badge_progress_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


