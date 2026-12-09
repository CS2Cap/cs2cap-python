# PortfolioOut

Summary of a saved portfolio.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Portfolio UUID. | 
**name** | **str** | Display name. | 
**item_count** | **int** | Number of items currently in the portfolio. | 
**currency** | **str** | Portfolio base currency (ISO 4217). | [optional] [default to 'USD']
**price_provider** | **str** |  | [optional] 
**total_value** | **int** |  | [optional] 
**change_24h_pct** | **float** |  | [optional] 
**source** | **str** | How the portfolio is maintained: &#39;manual&#39;, &#39;extension&#39; when the browser extension syncs its holdings, or &#39;steam_public&#39; when they come from the public Steam inventory. | 
**managed_steamid** | **str** |  | [optional] 
**managed_units** | [**List[ManagedUnitOut]**](ManagedUnitOut.md) |  | [optional] 
**icon_shape** | **str** | Portfolio icon shape. | [optional] [default to 'circle']
**icon_color** | **int** | Portfolio icon colour as a chart palette slot, 1-8. | [optional] [default to 1]
**created_at** | **datetime** | When the portfolio was created. | 
**updated_at** | **datetime** | When the portfolio was last modified. | 

## Example

```python
from cs2cap.models.portfolio_out import PortfolioOut

# TODO update the JSON string below
json = "{}"
# create an instance of PortfolioOut from a JSON string
portfolio_out_instance = PortfolioOut.from_json(json)
# print the JSON string representation of the object
print(PortfolioOut.to_json())

# convert the object into a dict
portfolio_out_dict = portfolio_out_instance.to_dict()
# create an instance of PortfolioOut from a dict
portfolio_out_from_dict = PortfolioOut.from_dict(portfolio_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


