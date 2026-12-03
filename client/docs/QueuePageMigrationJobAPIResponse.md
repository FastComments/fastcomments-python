# QueuePageMigrationJobAPIResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reason** | **str** |  | [optional] 
**code** | **str** |  | [optional] 
**batch_job_id** | **str** | Poll GET /api/v1/batch-jobs/{batchJobId} for progress and the result. | [optional] 
**status** | **str** |  | 

## Example

```python
from client.models.queue_page_migration_job_api_response import QueuePageMigrationJobAPIResponse

# TODO update the JSON string below
json = "{}"
# create an instance of QueuePageMigrationJobAPIResponse from a JSON string
queue_page_migration_job_api_response_instance = QueuePageMigrationJobAPIResponse.from_json(json)
# print the JSON string representation of the object
print(QueuePageMigrationJobAPIResponse.to_json())

# convert the object into a dict
queue_page_migration_job_api_response_dict = queue_page_migration_job_api_response_instance.to_dict()
# create an instance of QueuePageMigrationJobAPIResponse from a dict
queue_page_migration_job_api_response_from_dict = QueuePageMigrationJobAPIResponse.from_dict(queue_page_migration_job_api_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


