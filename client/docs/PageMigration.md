# PageMigration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** |  | 
**to** | **str** |  | 
**type** | [**PageMigrationType**](PageMigrationType.md) |  | 

## Example

```python
from client.models.page_migration import PageMigration

# TODO update the JSON string below
json = "{}"
# create an instance of PageMigration from a JSON string
page_migration_instance = PageMigration.from_json(json)
# print the JSON string representation of the object
print(PageMigration.to_json())

# convert the object into a dict
page_migration_dict = page_migration_instance.to_dict()
# create an instance of PageMigration from a dict
page_migration_from_dict = PageMigration.from_dict(page_migration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


