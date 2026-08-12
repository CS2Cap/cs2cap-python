# cs2cap.FeedApi

All URIs are relative to *https://api.cs2c.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**subscribe_to_bid_changes**](FeedApi.md#subscribe_to_bid_changes) | **GET** /v1/feed/bids | Subscribe to Bid Changes
[**subscribe_to_price_changes**](FeedApi.md#subscribe_to_price_changes) | **GET** /v1/feed/prices | Subscribe to Price Changes


# **subscribe_to_bid_changes**
> object subscribe_to_bid_changes(providers=providers, item_ids=item_ids, market_hash_names=market_hash_names)

Subscribe to Bid Changes

Server-Sent Events stream of buy-order (bid) changes. Same contract as `/v1/feed/prices`: fire-and-forget delivery, provider-cadence granularity, USD minor units. On reconnect, fetch current state from `/v1/bids`.

### Example

* Bearer Authentication (BearerAuth):

```python
import cs2cap
from cs2cap.models.all_providers import AllProviders
from cs2cap.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.cs2c.app
# See configuration.py for a list of all supported configuration parameters.
configuration = cs2cap.Configuration(
    host = "https://api.cs2c.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: BearerAuth
configuration = cs2cap.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with cs2cap.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = cs2cap.FeedApi(api_client)
    providers = [cs2cap.AllProviders()] # List[AllProviders] | Providers to stream. Repeatable, e.g. providers=steam&providers=csfloat. Omit to stream all providers. (optional)
    item_ids = [56] # List[int] | Optional exact catalog item_id filter (repeatable). Prefer this over `market_hash_names` for phased items (Dopplers, Gammas), where one market_hash_name covers every phase but each phase has its own item_id. (optional)
    market_hash_names = ['market_hash_names_example'] # List[str] | Optional market_hash_name filter (repeatable). For a phased item this matches every phase; use `item_ids` to select one. Combined with `item_ids`, at most 100 values per connection. (optional)

    try:
        # Subscribe to Bid Changes
        api_response = api_instance.subscribe_to_bid_changes(providers=providers, item_ids=item_ids, market_hash_names=market_hash_names)
        print("The response of FeedApi->subscribe_to_bid_changes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FeedApi->subscribe_to_bid_changes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **providers** | [**List[AllProviders]**](AllProviders.md)| Providers to stream. Repeatable, e.g. providers&#x3D;steam&amp;providers&#x3D;csfloat. Omit to stream all providers. | [optional] 
 **item_ids** | [**List[int]**](int.md)| Optional exact catalog item_id filter (repeatable). Prefer this over &#x60;market_hash_names&#x60; for phased items (Dopplers, Gammas), where one market_hash_name covers every phase but each phase has its own item_id. | [optional] 
 **market_hash_names** | [**List[str]**](str.md)| Optional market_hash_name filter (repeatable). For a phased item this matches every phase; use &#x60;item_ids&#x60; to select one. Combined with &#x60;item_ids&#x60;, at most 100 values per connection. | [optional] 

### Return type

**object**

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/event-stream

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Server-Sent Events stream. Emits a &#x60;ready&#x60; event on connect, then &#x60;prices.changed&#x60;/&#x60;bids.changed&#x60; events with changed items, plus &#x60;: ping&#x60; heartbeat comments roughly every 20 seconds. |  -  |
**401** | Missing or invalid authentication credentials. |  -  |
**403** | Authenticated but not permitted to access this resource. |  -  |
**429** | Rate limit exceeded (burst or monthly quota). |  * Retry-After - Seconds to wait before retrying when present. <br>  * X-RateLimit-Tier - Authenticated caller tier code when available. <br>  * X-RateLimit-Limit - Request limit for the rate-limit window that was exceeded. <br>  * X-RateLimit-Remaining - Remaining requests in the rate-limit window that was exceeded. <br>  * X-RateLimit-Reset - Seconds until the rate-limit window resets. <br>  |
**422** | Request validation failed. The detail list contains field-specific validation errors. |  * X-RateLimit-Tier - Authenticated caller tier code when available. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **subscribe_to_price_changes**
> object subscribe_to_price_changes(providers=providers, item_ids=item_ids, market_hash_names=market_hash_names)

Subscribe to Price Changes

Server-Sent Events stream of price changes. An event fires when a provider refresh detects added, updated, or removed listings — granularity follows each provider's refresh cadence (typically minutes).

Delivery is fire-and-forget: events during a disconnect are not replayed. On reconnect, fetch current state from `/v1/prices`, then resume the stream.

Prices are in USD minor units (2550 = $25.50).

### Example

* Bearer Authentication (BearerAuth):

```python
import cs2cap
from cs2cap.models.all_providers import AllProviders
from cs2cap.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.cs2c.app
# See configuration.py for a list of all supported configuration parameters.
configuration = cs2cap.Configuration(
    host = "https://api.cs2c.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: BearerAuth
configuration = cs2cap.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with cs2cap.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = cs2cap.FeedApi(api_client)
    providers = [cs2cap.AllProviders()] # List[AllProviders] | Providers to stream. Repeatable, e.g. providers=steam&providers=csfloat. Omit to stream all providers. (optional)
    item_ids = [56] # List[int] | Optional exact catalog item_id filter (repeatable). Prefer this over `market_hash_names` for phased items (Dopplers, Gammas), where one market_hash_name covers every phase but each phase has its own item_id. (optional)
    market_hash_names = ['market_hash_names_example'] # List[str] | Optional market_hash_name filter (repeatable). For a phased item this matches every phase; use `item_ids` to select one. Combined with `item_ids`, at most 100 values per connection. (optional)

    try:
        # Subscribe to Price Changes
        api_response = api_instance.subscribe_to_price_changes(providers=providers, item_ids=item_ids, market_hash_names=market_hash_names)
        print("The response of FeedApi->subscribe_to_price_changes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FeedApi->subscribe_to_price_changes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **providers** | [**List[AllProviders]**](AllProviders.md)| Providers to stream. Repeatable, e.g. providers&#x3D;steam&amp;providers&#x3D;csfloat. Omit to stream all providers. | [optional] 
 **item_ids** | [**List[int]**](int.md)| Optional exact catalog item_id filter (repeatable). Prefer this over &#x60;market_hash_names&#x60; for phased items (Dopplers, Gammas), where one market_hash_name covers every phase but each phase has its own item_id. | [optional] 
 **market_hash_names** | [**List[str]**](str.md)| Optional market_hash_name filter (repeatable). For a phased item this matches every phase; use &#x60;item_ids&#x60; to select one. Combined with &#x60;item_ids&#x60;, at most 100 values per connection. | [optional] 

### Return type

**object**

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/event-stream

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Server-Sent Events stream. Emits a &#x60;ready&#x60; event on connect, then &#x60;prices.changed&#x60;/&#x60;bids.changed&#x60; events with changed items, plus &#x60;: ping&#x60; heartbeat comments roughly every 20 seconds. |  -  |
**401** | Missing or invalid authentication credentials. |  -  |
**403** | Authenticated but not permitted to access this resource. |  -  |
**429** | Rate limit exceeded (burst or monthly quota). |  * Retry-After - Seconds to wait before retrying when present. <br>  * X-RateLimit-Tier - Authenticated caller tier code when available. <br>  * X-RateLimit-Limit - Request limit for the rate-limit window that was exceeded. <br>  * X-RateLimit-Remaining - Remaining requests in the rate-limit window that was exceeded. <br>  * X-RateLimit-Reset - Seconds until the rate-limit window resets. <br>  |
**422** | Request validation failed. The detail list contains field-specific validation errors. |  * X-RateLimit-Tier - Authenticated caller tier code when available. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

