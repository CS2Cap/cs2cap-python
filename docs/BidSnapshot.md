# BidSnapshot

Single buy-order snapshot at a point in time.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**item_id** | **int** | Normalized catalog item ID used by this API. | 
**market_hash_name** | **str** | Canonical Steam market hash name for the item. | 
**phase** | **str** |  | [optional] 
**provider** | **str** | Provider key used by this API. | 
**time** | **datetime** | ISO 8601 UTC timestamp of the buy-order observation. | 
**highest_bid** | **int** | Money amount in minor units of the response currency (for example USD cents when currency&#x3D;USD). Divide by 100 for display. | 
**currency** | **str** | ISO 4217 currency code for the value context. | 
**num_bids** | **int** | Number of active buy orders observed at this time. | 

## Example

```python
from cs2cap.models.bid_snapshot import BidSnapshot

# TODO update the JSON string below
json = "{}"
# create an instance of BidSnapshot from a JSON string
bid_snapshot_instance = BidSnapshot.from_json(json)
# print the JSON string representation of the object
print(BidSnapshot.to_json())

# convert the object into a dict
bid_snapshot_dict = bid_snapshot_instance.to_dict()
# create an instance of BidSnapshot from a dict
bid_snapshot_from_dict = BidSnapshot.from_dict(bid_snapshot_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


