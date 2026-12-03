# APIHashTag


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | **str** | Includes the #. | 
**url** | **str** |  | [optional] 
**created_at** | **datetime** |  | [optional] 

## Example

```python
from client.models.api_hash_tag import APIHashTag

# TODO update the JSON string below
json = "{}"
# create an instance of APIHashTag from a JSON string
api_hash_tag_instance = APIHashTag.from_json(json)
# print the JSON string representation of the object
print(APIHashTag.to_json())

# convert the object into a dict
api_hash_tag_dict = api_hash_tag_instance.to_dict()
# create an instance of APIHashTag from a dict
api_hash_tag_from_dict = APIHashTag.from_dict(api_hash_tag_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


