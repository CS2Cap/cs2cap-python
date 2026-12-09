# MarketIndicatorsItemData

Full indicator data for one item (individual mode).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**item_id** | **int** | Normalized catalog item ID used by this API. | 
**market_hash_name** | **str** | Canonical Steam market hash name for the item. | 
**phase** | **str** |  | [optional] 
**provider** | **str** | Provider key used by this API. | 
**interval** | **str** | Candle interval used for indicator computation. | 
**close_price_usd** | **str** | Latest composite close price as a decimal string in major units of the requested &#x60;currency&#x60;. Despite the &#x60;_usd&#x60; suffix, it is USD only when &#x60;currency&#x3D;USD&#x60;. | 
**momentum** | [**IndicatorMomentum**](IndicatorMomentum.md) | Momentum indicators. Price-level values (SMA, EMA, Bollinger Bands) are in major units of the requested &#x60;currency&#x60;; RSI is 0-100. | 
**volatility** | [**IndicatorVolatility**](IndicatorVolatility.md) | Volatility indicators. ATR and Keltner Channels are in major units of the requested &#x60;currency&#x60;. | 
**volume** | [**IndicatorVolume**](IndicatorVolume.md) | Volume indicators. VWAP is in major units of the requested &#x60;currency&#x60;. | 
**signals** | [**IndicatorSignals**](IndicatorSignals.md) | Signal labels derived from the indicators. | 
**coverage** | [**IndicatorDataCoverage**](IndicatorDataCoverage.md) | How many candles were available and which indicators they support. | 

## Example

```python
from cs2cap.models.market_indicators_item_data import MarketIndicatorsItemData

# TODO update the JSON string below
json = "{}"
# create an instance of MarketIndicatorsItemData from a JSON string
market_indicators_item_data_instance = MarketIndicatorsItemData.from_json(json)
# print the JSON string representation of the object
print(MarketIndicatorsItemData.to_json())

# convert the object into a dict
market_indicators_item_data_dict = market_indicators_item_data_instance.to_dict()
# create an instance of MarketIndicatorsItemData from a dict
market_indicators_item_data_from_dict = MarketIndicatorsItemData.from_dict(market_indicators_item_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


