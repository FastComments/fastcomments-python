# PageMigrationSuccess


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** |  | 
**to** | **str** |  | 
**type** | [**PageMigrationType**](PageMigrationType.md) |  | 
**status** | [**APIStatus**](APIStatus.md) |  | 
**comments_migrated** | **int** |  | 

## Example

```python
from client.models.page_migration_success import PageMigrationSuccess

# TODO update the JSON string below
json = "{}"
# create an instance of PageMigrationSuccess from a JSON string
page_migration_success_instance = PageMigrationSuccess.from_json(json)
# print the JSON string representation of the object
print(PageMigrationSuccess.to_json())

# convert the object into a dict
page_migration_success_dict = page_migration_success_instance.to_dict()
# create an instance of PageMigrationSuccess from a dict
page_migration_success_from_dict = PageMigrationSuccess.from_dict(page_migration_success_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


