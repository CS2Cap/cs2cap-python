# AssetAttributes

What sets one asset apart from other copies of the same item.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**float_value** | **float** |  | [optional] 
**paint_seed** | **int** |  | [optional] 
**name_tag** | **str** |  | [optional] 
**stickers** | [**List[PlacedStickerInfo]**](PlacedStickerInfo.md) | Applied stickers with slot, wear and placement. | [optional] 
**charms** | [**List[CharmInfo]**](CharmInfo.md) | Attached charms with pattern. | [optional] 

## Example

```python
from cs2cap.models.asset_attributes import AssetAttributes

# TODO update the JSON string below
json = "{}"
# create an instance of AssetAttributes from a JSON string
asset_attributes_instance = AssetAttributes.from_json(json)
# print the JSON string representation of the object
print(AssetAttributes.to_json())

# convert the object into a dict
asset_attributes_dict = asset_attributes_instance.to_dict()
# create an instance of AssetAttributes from a dict
asset_attributes_from_dict = AssetAttributes.from_dict(asset_attributes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


