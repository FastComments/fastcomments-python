# APIUser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**tenant_id** | **str** |  | [optional] 
**username** | **str** |  | 
**display_name** | **str** |  | [optional] 
**website_url** | **str** |  | [optional] 
**email** | **str** |  | [optional] 
**sign_up_date** | **int** |  | [optional] 
**created_from_url_id** | **str** |  | [optional] 
**created_from_tenant_id** | **str** |  | [optional] 
**avatar_src** | **str** |  | [optional] 
**locale** | **str** |  | [optional] 
**display_label** | **str** |  | [optional] 
**karma** | **float** |  | [optional] 
**has_blocked_users** | **bool** |  | [optional] 

## Example

```python
from client.models.api_user import APIUser

# TODO update the JSON string below
json = "{}"
# create an instance of APIUser from a JSON string
api_user_instance = APIUser.from_json(json)
# print the JSON string representation of the object
print(APIUser.to_json())

# convert the object into a dict
api_user_dict = api_user_instance.to_dict()
# create an instance of APIUser from a dict
api_user_from_dict = APIUser.from_dict(api_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


