"""
Smart Hashtag Rotation Service (Anti-Shadowban Engine)
Rotates through diverse, high-engagement hashtag pools to avoid repetitive tag flagging
and maximize reach across different explore page algorithms.
"""

import random
from typing import List

HASHTAG_POOLS = {
    "SUKOON": [
        "#sukoon", "#khamoshi", "#midnightthoughts", "#hindishayari",
        "#urdupoetry", "#peacefulmind", "#aestheticshayari", "#dilkibaat"
    ],
    "ATTITUDE": [
        "#selfrespect", "#attitudeshayari", "#hindiquotes", "#mindsetquotes",
        "#motivationalshayari", "#sigmaquotes", "#apnatime", "#lifelessons"
    ],
    "MOHABBAT": [
        "#mohabbat", "#ishqshayari", "#loveshayari", "#romanticshayari",
        "#dilkibaat", "#pyaar", "#urdushayari", "#aestheticquotes"
    ],
    "TANHAI": [
        "#tanhai", "#sadshayari", "#dardshayari", "#brokenheartquotes",
        "#twolineshayari", "#jazbaat", "#nightthoughts", "#hindipoetry"
    ],
    "ZINDAGI": [
        "#zindagi", "#realitycheck", "#truelines", "#deepquotes",
        "#maturity", "#hindishayari", "#lifequotes", "#shayarilover"
    ],
    "SUCCESS": [
        "#successmindset", "#grindquotes", "#motivationalquotes", "#focus",
        "#hindimotivation", "#hustleindia", "#dreamchasers", "#inspirationalquotes"
    ],
    "REEL_NICHE": [
        "#hindireels", "#shayarireels", "#poetryreels", "#aestheticreels", "#urdupoetryreels"
    ],
    "POST_NICHE": [
        "#shayariquotes", "#hindipoetry", "#urduquotes", "#aestheticposts", "#quoteoftheday"
    ]
}

BRAND_TAGS = ["#stangerman69"]

class HashtagRotator:
    def __init__(self):
        self.pool_names = ["SUKOON", "ATTITUDE", "MOHABBAT", "TANHAI", "ZINDAGI", "SUCCESS"]
        self.current_idx = 0

    def get_smart_hashtags(self, category: str = "", count: int = 5, media_type: str = "reel") -> str:
        """
        2026 Instagram Algorithm-Optimized Hashtag Selector:
        - Uses 4-5 hyper-niche relevant tags (avoids 14-tag spam like #foryou #trending #viralreels)
        - Zero duplicates guaranteed
        - Matches media_type ('reel' vs 'photo') so feed posts never get #reels tags
        """
        cat_upper = (category or "").upper()
        primary_name = None
        for key in self.pool_names:
            if key in cat_upper:
                primary_name = key
                break

        if not primary_name:
            if "LOVE" in cat_upper:
                primary_name = "MOHABBAT"
            elif "SELF" in cat_upper or "FOCUS" in cat_upper:
                primary_name = "ATTITUDE"
            elif "DARD" in cat_upper or "SAD" in cat_upper:
                primary_name = "TANHAI"
            elif "KHAMOSHI" in cat_upper or "AESTHETIC" in cat_upper:
                primary_name = "SUKOON"
            else:
                primary_name = self.pool_names[self.current_idx % len(self.pool_names)]
                self.current_idx += 1

        primary_tags = HASHTAG_POOLS[primary_name]
        type_tags = HASHTAG_POOLS["REEL_NICHE"] if media_type == "reel" else HASHTAG_POOLS["POST_NICHE"]

        k_primary = min(len(primary_tags), max(2, count - 2))
        chosen = random.sample(primary_tags, k_primary) + [random.choice(type_tags)] + BRAND_TAGS

        # Deduplicate preserving order
        unique_tags = list(dict.fromkeys(chosen))[:count]
        random.shuffle(unique_tags)
        return " ".join(unique_tags)
