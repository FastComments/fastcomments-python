# GetBatchJobsAPIResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reason** | **str** |  | [optional] 
**code** | **str** |  | [optional] 
**batch_jobs** | [**List[APIBatchJob]**](APIBatchJob.md) | Newest first, 100 per page. | [optional] 
**status** | **str** |  | 

## Example

```python
from client.models.get_batch_jobs_api_response import GetBatchJobsAPIResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetBatchJobsAPIResponse from a JSON string
get_batch_jobs_api_response_instance = GetBatchJobsAPIResponse.from_json(json)
# print the JSON string representation of the object
print(GetBatchJobsAPIResponse.to_json())

# convert the object into a dict
get_batch_jobs_api_response_dict = get_batch_jobs_api_response_instance.to_dict()
# create an instance of GetBatchJobsAPIResponse from a dict
get_batch_jobs_api_response_from_dict = GetBatchJobsAPIResponse.from_dict(get_batch_jobs_api_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


