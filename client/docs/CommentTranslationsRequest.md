# CommentTranslationsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comment_ids** | **List[str]** |  | 

## Example

```python
from client.models.comment_translations_request import CommentTranslationsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CommentTranslationsRequest from a JSON string
comment_translations_request_instance = CommentTranslationsRequest.from_json(json)
# print the JSON string representation of the object
print(CommentTranslationsRequest.to_json())

# convert the object into a dict
comment_translations_request_dict = comment_translations_request_instance.to_dict()
# create an instance of CommentTranslationsRequest from a dict
comment_translations_request_from_dict = CommentTranslationsRequest.from_dict(comment_translations_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


