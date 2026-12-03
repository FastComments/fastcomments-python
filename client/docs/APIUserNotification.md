# APIUserNotification


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**tenant_id** | **str** |  | 
**user_id** | **str** |  | [optional] 
**anon_user_id** | **str** |  | [optional] 
**url_id** | **str** |  | [optional] 
**url** | **str** |  | [optional] 
**page_title** | **str** |  | [optional] 
**related_object_type** | [**NotificationObjectType**](NotificationObjectType.md) |  | 
**related_object_id** | **str** |  | 
**viewed** | **bool** |  | 
**created_at** | **datetime** |  | 
**type** | [**NotificationType**](NotificationType.md) |  | 
**from_comment_id** | **str** |  | [optional] 
**from_vote_id** | **str** |  | [optional] 
**from_user_name** | **str** |  | [optional] 
**from_user_id** | **str** |  | [optional] 
**from_user_avatar_src** | **str** |  | [optional] 
**opted_out** | **bool** |  | [optional] 

## Example

```python
from client.models.api_user_notification import APIUserNotification

# TODO update the JSON string below
json = "{}"
# create an instance of APIUserNotification from a JSON string
api_user_notification_instance = APIUserNotification.from_json(json)
# print the JSON string representation of the object
print(APIUserNotification.to_json())

# convert the object into a dict
api_user_notification_dict = api_user_notification_instance.to_dict()
# create an instance of APIUserNotification from a dict
api_user_notification_from_dict = APIUserNotification.from_dict(api_user_notification_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


