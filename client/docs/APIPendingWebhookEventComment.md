# APIPendingWebhookEventComment

The stored comment, which still uses _id. Internal fields may be present too.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**tenant_id** | **str** |  | [optional] 
**url_id** | **str** |  | [optional] 
**url** | **str** |  | [optional] 
**page_title** | **str** |  | [optional] 
**user_id** | **str** |  | [optional] 
**anon_user_id** | **str** |  | [optional] 
**commenter_email** | **str** |  | [optional] 
**commenter_name** | **str** |  | [optional] 
**commenter_link** | **str** |  | [optional] 
**comment** | **str** |  | [optional] 
**comment_html** | **str** |  | [optional] 
**parent_id** | **str** |  | [optional] 
**var_date** | **datetime** |  | [optional] 
**expire_at** | **datetime** |  | [optional] 
**votes** | **int** |  | [optional] 
**votes_up** | **int** |  | [optional] 
**votes_down** | **int** |  | [optional] 
**flag_count** | **int** |  | [optional] 
**rating** | **float** |  | [optional] 
**verified** | **bool** |  | [optional] 
**reviewed** | **bool** |  | [optional] 
**approved** | **bool** |  | [optional] 
**imported** | **bool** |  | [optional] 
**is_spam** | **bool** |  | [optional] 
**is_deleted** | **bool** |  | [optional] 
**is_deleted_user** | **bool** |  | [optional] 
**is_by_admin** | **bool** |  | [optional] 
**is_by_moderator** | **bool** |  | [optional] 
**is_pinned** | **bool** |  | [optional] 
**is_locked** | **bool** |  | [optional] 
**has_images** | **bool** |  | [optional] 
**has_links** | **bool** |  | [optional] 
**has_code** | **bool** |  | [optional] 
**locale** | **str** |  | [optional] 
**external_id** | **str** |  | [optional] 
**external_parent_id** | **str** |  | [optional] 
**avatar_src** | **str** |  | [optional] 
**display_label** | **str** |  | [optional] 
**domain** | **str** |  | [optional] 
**mentions** | [**List[CommentUserMentionInfo]**](CommentUserMentionInfo.md) |  | [optional] 
**hash_tags** | [**List[CommentUserHashTagInfo]**](CommentUserHashTagInfo.md) |  | [optional] 
**badges** | [**List[CommentUserBadgeInfo]**](CommentUserBadgeInfo.md) |  | [optional] 
**moderation_group_ids** | **List[str]** |  | [optional] 
**feedback_ids** | **List[str]** |  | [optional] 
**poll** | **object** |  | [optional] 
**meta** | **Dict[str, object]** | Construct a type with a set of properties K of type T | [optional] 

## Example

```python
from client.models.api_pending_webhook_event_comment import APIPendingWebhookEventComment

# TODO update the JSON string below
json = "{}"
# create an instance of APIPendingWebhookEventComment from a JSON string
api_pending_webhook_event_comment_instance = APIPendingWebhookEventComment.from_json(json)
# print the JSON string representation of the object
print(APIPendingWebhookEventComment.to_json())

# convert the object into a dict
api_pending_webhook_event_comment_dict = api_pending_webhook_event_comment_instance.to_dict()
# create an instance of APIPendingWebhookEventComment from a dict
api_pending_webhook_event_comment_from_dict = APIPendingWebhookEventComment.from_dict(api_pending_webhook_event_comment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


