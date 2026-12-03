# APITenantUser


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
**verified** | **bool** |  | [optional] 
**login_count** | **int** |  | [optional] 
**opted_in_notifications** | **bool** |  | [optional] 
**opted_in_tenant_notifications** | **bool** |  | [optional] 
**hide_account_code** | **bool** |  | [optional] 
**is_help_request_admin** | **bool** |  | [optional] 
**is_account_owner** | **bool** |  | [optional] 
**is_admin_admin** | **bool** |  | [optional] 
**is_billing_admin** | **bool** |  | [optional] 
**is_analytics_admin** | **bool** |  | [optional] 
**is_customization_admin** | **bool** |  | [optional] 
**is_manage_data_admin** | **bool** |  | [optional] 
**is_comment_moderator_admin** | **bool** |  | [optional] 
**is_api_admin** | **bool** |  | [optional] 
**moderator_ids** | **List[str]** |  | [optional] 
**digest_email_frequency** | [**DigestEmailFrequency**](DigestEmailFrequency.md) |  | [optional] 
**last_login_date** | **datetime** |  | [optional] 

## Example

```python
from client.models.api_tenant_user import APITenantUser

# TODO update the JSON string below
json = "{}"
# create an instance of APITenantUser from a JSON string
api_tenant_user_instance = APITenantUser.from_json(json)
# print the JSON string representation of the object
print(APITenantUser.to_json())

# convert the object into a dict
api_tenant_user_dict = api_tenant_user_instance.to_dict()
# create an instance of APITenantUser from a dict
api_tenant_user_from_dict = APITenantUser.from_dict(api_tenant_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


