# GetBatchJobAPIResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reason** | **str** |  | [optional] 
**code** | **str** |  | [optional] 
**batch_job** | [**APIBatchJob**](APIBatchJob.md) |  | [optional] 
**status** | **str** |  | 

## Example

```python
from client.models.get_batch_job_api_response import GetBatchJobAPIResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetBatchJobAPIResponse from a JSON string
get_batch_job_api_response_instance = GetBatchJobAPIResponse.from_json(json)
# print the JSON string representation of the object
print(GetBatchJobAPIResponse.to_json())

# convert the object into a dict
get_batch_job_api_response_dict = get_batch_job_api_response_instance.to_dict()
# create an instance of GetBatchJobAPIResponse from a dict
get_batch_job_api_response_from_dict = GetBatchJobAPIResponse.from_dict(get_batch_job_api_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


