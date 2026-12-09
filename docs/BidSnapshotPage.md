# BidSnapshotPage

Paginated buy-order snapshots.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**meta** | [**PriceHistoryMeta**](PriceHistoryMeta.md) | Response metadata for this payload. | 
**items** | [**List[BidSnapshot]**](BidSnapshot.md) | List of returned items. | 
**pagination** | [**CursorPaginationMeta**](CursorPaginationMeta.md) | Pagination metadata for this response. | 

## Example

```python
from cs2cap.models.bid_snapshot_page import BidSnapshotPage

# TODO update the JSON string below
json = "{}"
# create an instance of BidSnapshotPage from a JSON string
bid_snapshot_page_instance = BidSnapshotPage.from_json(json)
# print the JSON string representation of the object
print(BidSnapshotPage.to_json())

# convert the object into a dict
bid_snapshot_page_dict = bid_snapshot_page_instance.to_dict()
# create an instance of BidSnapshotPage from a dict
bid_snapshot_page_from_dict = BidSnapshotPage.from_dict(bid_snapshot_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


