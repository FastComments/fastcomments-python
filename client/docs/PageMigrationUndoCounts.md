# PageMigrationUndoCounts


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**restored** | **int** | Records put back to their pre-migration values. | 
**skipped** | **int** | Records left alone because they changed after the migration, or no longer exist. | 
**not_restorable** | **int** | Records a page merge or duplicate cleanup deleted during the migration. These cannot be brought back. | 

## Example

```python
from client.models.page_migration_undo_counts import PageMigrationUndoCounts

# TODO update the JSON string below
json = "{}"
# create an instance of PageMigrationUndoCounts from a JSON string
page_migration_undo_counts_instance = PageMigrationUndoCounts.from_json(json)
# print the JSON string representation of the object
print(PageMigrationUndoCounts.to_json())

# convert the object into a dict
page_migration_undo_counts_dict = page_migration_undo_counts_instance.to_dict()
# create an instance of PageMigrationUndoCounts from a dict
page_migration_undo_counts_from_dict = PageMigrationUndoCounts.from_dict(page_migration_undo_counts_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


