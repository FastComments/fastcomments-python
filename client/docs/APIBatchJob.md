# APIBatchJob


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page_migration_undo_result** | [**PageMigrationUndoCounts**](PageMigrationUndoCounts.md) |  | [optional] 
**undo_id** | **str** | migrate-pages: set once the job has finished. Pass to POST /api/v1/pages/migrations/{undoId}/undo within 90 days. undo-page-migration: the migration being undone. | [optional] 
**page_migration_results** | [**List[APIBatchJobPageMigrationResultsInner]**](APIBatchJobPageMigrationResultsInner.md) | migrate-pages: one entry per finished migration, in request order. | [optional] 
**total_count** | **int** | Total work, when known up front. | [optional] 
**processed_count** | **int** | Work done so far. The unit depends on the type: migrations finished for migrate-pages, records restored for undo-page-migration, rows for imports and exports. | 
**completed_at** | **datetime** |  | [optional] 
**created_at** | **datetime** |  | 
**status** | **str** | requested, running, success or failed. | 
**type** | **str** | For example migrate-pages, undo-page-migration, export, import. | 
**id** | **str** |  | 

## Example

```python
from client.models.api_batch_job import APIBatchJob

# TODO update the JSON string below
json = "{}"
# create an instance of APIBatchJob from a JSON string
api_batch_job_instance = APIBatchJob.from_json(json)
# print the JSON string representation of the object
print(APIBatchJob.to_json())

# convert the object into a dict
api_batch_job_dict = api_batch_job_instance.to_dict()
# create an instance of APIBatchJob from a dict
api_batch_job_from_dict = APIBatchJob.from_dict(api_batch_job_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


