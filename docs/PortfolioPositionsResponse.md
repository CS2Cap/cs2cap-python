# PortfolioPositionsResponse

A page of grouped portfolio positions with totals over the filtered set.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[PortfolioPositionOut]**](PortfolioPositionOut.md) | Positions on this page. | 
**total_positions** | **int** | Positions matching the filters, across all pages. | 
**total_quantity** | **int** | Units across all matching positions, scoped to the unit under &#x60;casket_id&#x60;. | 
**total_value** | **int** | Value of all matching positions at best ask, in the portfolio currency, scoped to the unit under &#x60;casket_id&#x60;. Money amount in minor units of the response currency (for example USD cents when currency&#x3D;USD). Divide by 100 for display. | 
**offset** | **int** | Number of positions skipped. | 
**limit** | **int** | Maximum positions per page. | 

## Example

```python
from cs2cap.models.portfolio_positions_response import PortfolioPositionsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PortfolioPositionsResponse from a JSON string
portfolio_positions_response_instance = PortfolioPositionsResponse.from_json(json)
# print the JSON string representation of the object
print(PortfolioPositionsResponse.to_json())

# convert the object into a dict
portfolio_positions_response_dict = portfolio_positions_response_instance.to_dict()
# create an instance of PortfolioPositionsResponse from a dict
portfolio_positions_response_from_dict = PortfolioPositionsResponse.from_dict(portfolio_positions_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


