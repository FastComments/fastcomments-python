# PageMigrationFailure


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** |  | 
**to** | **str** |  | 
**type** | [**PageMigrationType**](PageMigrationType.md) |  | 
**status** | [**APIStatus**](APIStatus.md) |  | 
**code** | **str** |  | 
**reason** | **str** |  | 

## Example

```python
from client.models.page_migration_failure import PageMigrationFailure

# TODO update the JSON string below
json = "{}"
# create an instance of PageMigrationFailure from a JSON string
page_migration_failure_instance = PageMigrationFailure.from_json(json)
# print the JSON string representation of the object
print(PageMigrationFailure.to_json())

# convert the object into a dict
page_migration_failure_dict = page_migration_failure_instance.to_dict()
# create an instance of PageMigrationFailure from a dict
page_migration_failure_from_dict = PageMigrationFailure.from_dict(page_migration_failure_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


