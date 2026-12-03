# GetPageReactsAPIResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reason** | **str** |  | [optional] 
**code** | **str** |  | [optional] 
**users** | [**List[PageCustomReactUser]**](PageCustomReactUser.md) | One entry per react, most recent first. Present when includeUserInfo is passed. Capped at 100 reacts. | [optional] 
**counts** | **Dict[str, float]** | Construct a type with a set of properties K of type T | [optional] 
**status** | **str** |  | 

## Example

```python
from client.models.get_page_reacts_api_response import GetPageReactsAPIResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetPageReactsAPIResponse from a JSON string
get_page_reacts_api_response_instance = GetPageReactsAPIResponse.from_json(json)
# print the JSON string representation of the object
print(GetPageReactsAPIResponse.to_json())

# convert the object into a dict
get_page_reacts_api_response_dict = get_page_reacts_api_response_instance.to_dict()
# create an instance of GetPageReactsAPIResponse from a dict
get_page_reacts_api_response_from_dict = GetPageReactsAPIResponse.from_dict(get_page_reacts_api_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


