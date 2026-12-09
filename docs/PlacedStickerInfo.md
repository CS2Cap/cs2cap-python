# PlacedStickerInfo

A sticker with its custom placement, when one was set.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Display name for this entity. | 
**slot** | **int** | Sticker slot index on the item. | 
**wear** | **float** |  | [optional] 
**offset_x** | **float** |  | [optional] 
**offset_y** | **float** |  | [optional] 
**rotation** | **float** |  | [optional] 

## Example

```python
from cs2cap.models.placed_sticker_info import PlacedStickerInfo

# TODO update the JSON string below
json = "{}"
# create an instance of PlacedStickerInfo from a JSON string
placed_sticker_info_instance = PlacedStickerInfo.from_json(json)
# print the JSON string representation of the object
print(PlacedStickerInfo.to_json())

# convert the object into a dict
placed_sticker_info_dict = placed_sticker_info_instance.to_dict()
# create an instance of PlacedStickerInfo from a dict
placed_sticker_info_from_dict = PlacedStickerInfo.from_dict(placed_sticker_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


