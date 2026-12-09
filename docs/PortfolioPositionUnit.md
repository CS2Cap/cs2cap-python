# PortfolioPositionUnit

Quantity of a position held in one storage location.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**casket_id** | **str** |  | 
**quantity** | **int** | Units of the item held in this location. | 

## Example

```python
from cs2cap.models.portfolio_position_unit import PortfolioPositionUnit

# TODO update the JSON string below
json = "{}"
# create an instance of PortfolioPositionUnit from a JSON string
portfolio_position_unit_instance = PortfolioPositionUnit.from_json(json)
# print the JSON string representation of the object
print(PortfolioPositionUnit.to_json())

# convert the object into a dict
portfolio_position_unit_dict = portfolio_position_unit_instance.to_dict()
# create an instance of PortfolioPositionUnit from a dict
portfolio_position_unit_from_dict = PortfolioPositionUnit.from_dict(portfolio_position_unit_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


