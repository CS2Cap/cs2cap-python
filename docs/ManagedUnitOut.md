# ManagedUnitOut

A storage unit of the Steam account synced into a portfolio.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**casket_id** | **str** | Game coordinator item id of the storage unit. | 
**name** | **str** | Custom name of the storage unit; empty when unnamed. | 
**item_count** | **int** | Number of items the storage unit holds. | 

## Example

```python
from cs2cap.models.managed_unit_out import ManagedUnitOut

# TODO update the JSON string below
json = "{}"
# create an instance of ManagedUnitOut from a JSON string
managed_unit_out_instance = ManagedUnitOut.from_json(json)
# print the JSON string representation of the object
print(ManagedUnitOut.to_json())

# convert the object into a dict
managed_unit_out_dict = managed_unit_out_instance.to_dict()
# create an instance of ManagedUnitOut from a dict
managed_unit_out_from_dict = ManagedUnitOut.from_dict(managed_unit_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


