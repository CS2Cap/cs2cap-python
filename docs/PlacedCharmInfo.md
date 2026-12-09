# PlacedCharmInfo

A charm on a sold item, with its position on the weapon when the provider reports it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Display name for this entity. | 
**pattern_id** | **int** |  | [optional] 
**offset_x** | **float** |  | [optional] 
**offset_y** | **float** |  | [optional] 
**offset_z** | **float** |  | [optional] 

## Example

```python
from cs2cap.models.placed_charm_info import PlacedCharmInfo

# TODO update the JSON string below
json = "{}"
# create an instance of PlacedCharmInfo from a JSON string
placed_charm_info_instance = PlacedCharmInfo.from_json(json)
# print the JSON string representation of the object
print(PlacedCharmInfo.to_json())

# convert the object into a dict
placed_charm_info_dict = placed_charm_info_instance.to_dict()
# create an instance of PlacedCharmInfo from a dict
placed_charm_info_from_dict = PlacedCharmInfo.from_dict(placed_charm_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


