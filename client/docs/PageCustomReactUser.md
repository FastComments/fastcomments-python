# PageCustomReactUser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**avatar_src** | **str** |  | [optional] 
**display_name** | **str** |  | [optional] 
**username** | **str** |  | 
**user_id** | **str** |  | 
**react_id** | **str** |  | 

## Example

```python
from client.models.page_custom_react_user import PageCustomReactUser

# TODO update the JSON string below
json = "{}"
# create an instance of PageCustomReactUser from a JSON string
page_custom_react_user_instance = PageCustomReactUser.from_json(json)
# print the JSON string representation of the object
print(PageCustomReactUser.to_json())

# convert the object into a dict
page_custom_react_user_dict = page_custom_react_user_instance.to_dict()
# create an instance of PageCustomReactUser from a dict
page_custom_react_user_from_dict = PageCustomReactUser.from_dict(page_custom_react_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


