# MigrateAPIPagesData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**migrations** | [**List[PageMigration]**](PageMigration.md) | Run in the order given, so a -&gt; b then b -&gt; c works. At most 100. | 

## Example

```python
from client.models.migrate_api_pages_data import MigrateAPIPagesData

# TODO update the JSON string below
json = "{}"
# create an instance of MigrateAPIPagesData from a JSON string
migrate_api_pages_data_instance = MigrateAPIPagesData.from_json(json)
# print the JSON string representation of the object
print(MigrateAPIPagesData.to_json())

# convert the object into a dict
migrate_api_pages_data_dict = migrate_api_pages_data_instance.to_dict()
# create an instance of MigrateAPIPagesData from a dict
migrate_api_pages_data_from_dict = MigrateAPIPagesData.from_dict(migrate_api_pages_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


