# SteamInventoryLookupResponse

Response envelope for GET /v1/inventory/steam/lookup.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[SteamInventoryItem]**](SteamInventoryItem.md) | Items in the inventory. | 
**total_count** | **int** | Total inventory count reported by Steam. | 
**profile** | [**SteamProfileSummary**](SteamProfileSummary.md) |  | [optional] 

## Example

```python
from cs2cap.models.steam_inventory_lookup_response import SteamInventoryLookupResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SteamInventoryLookupResponse from a JSON string
steam_inventory_lookup_response_instance = SteamInventoryLookupResponse.from_json(json)
# print the JSON string representation of the object
print(SteamInventoryLookupResponse.to_json())

# convert the object into a dict
steam_inventory_lookup_response_dict = steam_inventory_lookup_response_instance.to_dict()
# create an instance of SteamInventoryLookupResponse from a dict
steam_inventory_lookup_response_from_dict = SteamInventoryLookupResponse.from_dict(steam_inventory_lookup_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


