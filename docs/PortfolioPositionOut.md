# PortfolioPositionOut

One item held in a portfolio, with all its entries grouped.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**item_id** | **int** | Catalog item ID. | 
**market_hash_name** | **str** | Steam market hash name. | 
**phase** | **str** |  | [optional] 
**quantity** | **int** | Total units held across all entries; with a &#x60;casket_id&#x60; filter, only the units held in that storage unit. | 
**entry_count** | **int** | Number of stored entries (rows) behind this position, within the active storage-unit filter when one is set. | 
**entry_id** | **str** |  | [optional] 
**image_url** | **str** |  | [optional] 
**rarity_color** | **str** |  | [optional] 
**item_type** | **str** |  | [optional] 
**item_subtype** | **str** |  | [optional] 
**best_ask** | **int** |  | [optional] 
**item_value** | **int** |  | [optional] 
**providers** | [**List[BatchPriceQuote]**](BatchPriceQuote.md) | Per-provider price quotes, once per position. | [optional] 
**units** | [**List[PortfolioPositionUnit]**](PortfolioPositionUnit.md) | Quantity in every storage location of the item, regardless of any &#x60;casket_id&#x60; filter. Main inventory (null) first, then unit ids ordered as strings. | 
**change_24h_pct** | **float** |  | [optional] 
**change_7d_pct** | **float** |  | [optional] 
**change_30d_pct** | **float** |  | [optional] 
**spark_30d** | **List[Optional[int]]** |  | [optional] 
**attributes** | [**AssetAttributes**](AssetAttributes.md) |  | [optional] 

## Example

```python
from cs2cap.models.portfolio_position_out import PortfolioPositionOut

# TODO update the JSON string below
json = "{}"
# create an instance of PortfolioPositionOut from a JSON string
portfolio_position_out_instance = PortfolioPositionOut.from_json(json)
# print the JSON string representation of the object
print(PortfolioPositionOut.to_json())

# convert the object into a dict
portfolio_position_out_dict = portfolio_position_out_instance.to_dict()
# create an instance of PortfolioPositionOut from a dict
portfolio_position_out_from_dict = PortfolioPositionOut.from_dict(portfolio_position_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


