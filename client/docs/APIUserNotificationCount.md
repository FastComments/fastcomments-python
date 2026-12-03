# APIUserNotificationCount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**count** | **float** |  | 
**created_at** | **datetime** |  | [optional] 
**expire_at** | **datetime** |  | [optional] 

## Example

```python
from client.models.api_user_notification_count import APIUserNotificationCount

# TODO update the JSON string below
json = "{}"
# create an instance of APIUserNotificationCount from a JSON string
api_user_notification_count_instance = APIUserNotificationCount.from_json(json)
# print the JSON string representation of the object
print(APIUserNotificationCount.to_json())

# convert the object into a dict
api_user_notification_count_dict = api_user_notification_count_instance.to_dict()
# create an instance of APIUserNotificationCount from a dict
api_user_notification_count_from_dict = APIUserNotificationCount.from_dict(api_user_notification_count_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


