# APIBatchJobPageMigrationResultsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** |  | 
**to** | **str** |  | 
**type** | [**PageMigrationType**](PageMigrationType.md) |  | 
**status** | [**APIStatus**](APIStatus.md) |  | 
**comments_migrated** | **int** |  | [optional] 
**code** | **str** |  | [optional] 
**reason** | **str** |  | [optional] 

## Example

```python
from client.models.api_batch_job_page_migration_results_inner import APIBatchJobPageMigrationResultsInner

# TODO update the JSON string below
json = "{}"
# create an instance of APIBatchJobPageMigrationResultsInner from a JSON string
api_batch_job_page_migration_results_inner_instance = APIBatchJobPageMigrationResultsInner.from_json(json)
# print the JSON string representation of the object
print(APIBatchJobPageMigrationResultsInner.to_json())

# convert the object into a dict
api_batch_job_page_migration_results_inner_dict = api_batch_job_page_migration_results_inner_instance.to_dict()
# create an instance of APIBatchJobPageMigrationResultsInner from a dict
api_batch_job_page_migration_results_inner_from_dict = APIBatchJobPageMigrationResultsInner.from_dict(api_batch_job_page_migration_results_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


