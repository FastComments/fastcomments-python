# CommentTranslationsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**APIStatus**](APIStatus.md) |  | 
**locale** | **str** |  | 
**translations** | [**Dict[str, Optional[CommentTranslationPublic]]**](CommentTranslationPublic.md) | Construct a type with a set of properties K of type T | 
**failed** | **List[str]** | Comment ids that failed transiently and may be retried. | 

## Example

```python
from client.models.comment_translations_response import CommentTranslationsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CommentTranslationsResponse from a JSON string
comment_translations_response_instance = CommentTranslationsResponse.from_json(json)
# print the JSON string representation of the object
print(CommentTranslationsResponse.to_json())

# convert the object into a dict
comment_translations_response_dict = comment_translations_response_instance.to_dict()
# create an instance of CommentTranslationsResponse from a dict
comment_translations_response_from_dict = CommentTranslationsResponse.from_dict(comment_translations_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


