# GetPageLikesAPIResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reason** | **str** |  | [optional] 
**code** | **str** |  | [optional] 
**users** | [**List[PageReactUser]**](PageReactUser.md) | Most recent first. Present when includeUserInfo is passed. Capped at 100 reacts. | [optional] 
**like_count** | **int** |  | [optional] 
**status** | **str** |  | 

## Example

```python
from client.models.get_page_likes_api_response import GetPageLikesAPIResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetPageLikesAPIResponse from a JSON string
get_page_likes_api_response_instance = GetPageLikesAPIResponse.from_json(json)
# print the JSON string representation of the object
print(GetPageLikesAPIResponse.to_json())

# convert the object into a dict
get_page_likes_api_response_dict = get_page_likes_api_response_instance.to_dict()
# create an instance of GetPageLikesAPIResponse from a dict
get_page_likes_api_response_from_dict = GetPageLikesAPIResponse.from_dict(get_page_likes_api_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


