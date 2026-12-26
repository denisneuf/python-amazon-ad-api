"""
Amazon DSP API package.

Exports all DSP client classes and the amazon_dsp namespace for vendor tree docs.
"""

from .advertiser import DspAdvertiser
from .ad_group_and_campaign import DspAdGroupAndCampaign
from .ad_creative_association import DspAdCreativeAssociation
from .audience_create import DspAudienceCreate
from .bid_adjustments import DspBidAdjustments
from .campaign_flights import DspCampaignFlights
from .campaign_insights import DspCampaignInsights
from .combined_audiences import DspCombinedAudiences
from .conversion_tracking_products import DspConversionTrackingProducts
from .conversions import DspConversions
from .creatives import DspAdCreatives, DspCreatives
from .deal_permissions import DspDealAdvertiserPermissions
from .deal_proposals import DspDealProposals
from .deals_management import DspDealsManagement
from .deals import DspDeals
from .discovery_advertised_product_categories import DspDiscoveryAdvertisedProductCategories
from .discovery_apps import DspDiscoveryApps
from .discovery_domain_lists import DspDiscoveryDomainLists
from .discovery_geo_locations import DspDiscoveryGeoLocations
from .discovery_iab_content import DspDiscoveryIabContentCategories
from .discovery_inventory_source_exchanges import DspDiscoveryInventorySourceExchanges
from .discovery_products import DspDiscoveryProducts
from .discovery_third_party_target_segments import DspDiscoveryThirdPartyTargetSegments
from .frequency_associations import DspFrequencyAssociations
from .frequency_groups import DspFrequencyGroups
from .frequency_insights import DspFrequencyInsights
from .guidance import DspGuidance
from .inherited_settings import DspInheritedSettings
from .inventory_groups import DspInventoryGroups
from .measurement import DspMeasurement
from .quick_actions import DspQuickActions
from .seats_management import DspSeatsManagement
from .seats import DspSeats
from .target_kpi_recommendations import DspTargetKpiRecommendations
from .targeting import DspTargeting

# Namespace for vendor tree docs (mirrors amc.amazon_marketing_cloud)
amazon_dsp = "Amazon DSP"

__all__ = [
    "DspAdvertiser",
    "DspAdGroupAndCampaign",
    "DspAdCreativeAssociation",
    "DspAudienceCreate",
    "DspBidAdjustments",
    "DspCampaignFlights",
    "DspCampaignInsights",
    "DspCombinedAudiences",
    "DspConversionTrackingProducts",
    "DspConversions",
    "DspAdCreatives",
    "DspCreatives",
    "DspDealAdvertiserPermissions",
    "DspDealProposals",
    "DspDealsManagement",
    "DspDeals",
    "DspDiscoveryAdvertisedProductCategories",
    "DspDiscoveryApps",
    "DspDiscoveryDomainLists",
    "DspDiscoveryGeoLocations",
    "DspDiscoveryIabContentCategories",
    "DspDiscoveryInventorySourceExchanges",
    "DspDiscoveryProducts",
    "DspDiscoveryThirdPartyTargetSegments",
    "DspFrequencyAssociations",
    "DspFrequencyGroups",
    "DspFrequencyInsights",
    "DspGuidance",
    "DspInheritedSettings",
    "DspInventoryGroups",
    "DspMeasurement",
    "DspQuickActions",
    "DspSeatsManagement",
    "DspSeats",
    "DspTargetKpiRecommendations",
    "DspTargeting",
    "amazon_dsp",
]