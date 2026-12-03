# APIFeedPost


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**tenant_id** | **str** |  | 
**title** | **str** |  | [optional] 
**from_user_id** | **str** |  | [optional] 
**from_user_display_name** | **str** |  | [optional] 
**from_user_avatar** | **str** |  | [optional] 
**from_ip_hash** | **str** |  | [optional] 
**tags** | **List[str]** |  | [optional] 
**weight** | **float** |  | [optional] 
**meta** | **Dict[str, str]** | Construct a type with a set of properties K of type T | [optional] 
**content_html** | **str** |  | [optional] 
**media** | [**List[FeedPostMediaItem]**](FeedPostMediaItem.md) |  | [optional] 
**links** | [**List[FeedPostLink]**](FeedPostLink.md) |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**reacts** | **Dict[str, int]** |  | [optional] 
**comment_count** | **int** |  | [optional] 

## Example

```python
from client.models.api_feed_post import APIFeedPost

# TODO update the JSON string below
json = "{}"
# create an instance of APIFeedPost from a JSON string
api_feed_post_instance = APIFeedPost.from_json(json)
# print the JSON string representation of the object
print(APIFeedPost.to_json())

# convert the object into a dict
api_feed_post_dict = api_feed_post_instance.to_dict()
# create an instance of APIFeedPost from a dict
api_feed_post_from_dict = APIFeedPost.from_dict(api_feed_post_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


