# WebhookComment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**url_id** | **str** |  | 
**url** | **str** |  | 
**user_id** | **str** |  | 
**commenter_email** | **str** |  | 
**commenter_name** | **str** |  | 
**comment** | **str** |  | 
**comment_html** | **str** |  | 
**external_id** | **str** |  | 
**parent_id** | **str** |  | 
**var_date** | **str** |  | 
**votes** | **float** |  | 
**votes_up** | **float** |  | 
**votes_down** | **float** |  | 
**verified** | **bool** |  | 
**verified_date** | **str** |  | 
**reviewed** | **bool** |  | 
**avatar_src** | **str** |  | 
**is_spam** | **bool** |  | 
**ai_determined_spam** | **bool** |  | 
**has_images** | **bool** |  | 
**page_number** | **float** |  | 
**page_number_of** | **float** |  | 
**page_number_nf** | **float** |  | 
**approved** | **bool** |  | 
**locale** | **str** |  | 
**mentions** | [**List[CommentUserMentionInfo]**](CommentUserMentionInfo.md) |  | 
**domain** | **str** |  | 
**moderation_group_ids** | **List[str]** |  | 
**badges** | [**List[CommentUserBadgeInfo]**](CommentUserBadgeInfo.md) |  | 

## Example

```python
from client.models.webhook_comment import WebhookComment

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookComment from a JSON string
webhook_comment_instance = WebhookComment.from_json(json)
# print the JSON string representation of the object
print(WebhookComment.to_json())

# convert the object into a dict
webhook_comment_dict = webhook_comment_instance.to_dict()
# create an instance of WebhookComment from a dict
webhook_comment_from_dict = WebhookComment.from_dict(webhook_comment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


