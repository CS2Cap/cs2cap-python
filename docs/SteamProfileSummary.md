# SteamProfileSummary

Public Steam profile summary for a looked-up account.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**steam_id64** | **str** | Resolved Steam64ID of the profile. | 
**persona_name** | **str** | Steam persona (display) name. | 
**avatar_url** | **str** |  | [optional] 

## Example

```python
from cs2cap.models.steam_profile_summary import SteamProfileSummary

# TODO update the JSON string below
json = "{}"
# create an instance of SteamProfileSummary from a JSON string
steam_profile_summary_instance = SteamProfileSummary.from_json(json)
# print the JSON string representation of the object
print(SteamProfileSummary.to_json())

# convert the object into a dict
steam_profile_summary_dict = steam_profile_summary_instance.to_dict()
# create an instance of SteamProfileSummary from a dict
steam_profile_summary_from_dict = SteamProfileSummary.from_dict(steam_profile_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


