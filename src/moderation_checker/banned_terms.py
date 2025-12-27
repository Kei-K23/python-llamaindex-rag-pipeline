from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class BannedTerm:
    term: str
    severity: int   # 1 = low, 5 = critical
    category: str
    is_phrase: bool = False


BANNED_TERMS: List[BannedTerm] = [
    # Harassment/Insults
    BannedTerm("idiot", 2, "harassment"),
    BannedTerm("moron", 2, "harassment"),
    BannedTerm("loser", 2, "harassment"),
    BannedTerm("stupid", 2, "harassment"),
    BannedTerm("dumb", 2, "harassment"),
    BannedTerm("retard", 4, "harassment"),
    BannedTerm("retarded", 4, "harassment"),
    BannedTerm("imbecile", 2, "harassment"),
    BannedTerm("fool", 2, "harassment"),
    BannedTerm("ignorant", 2, "harassment"),
    BannedTerm("incompetent", 2, "harassment"),

    # Abuse/Profanity
    BannedTerm("fuck", 4, "abuse"),
    BannedTerm("fucking", 4, "abuse"),
    BannedTerm("shit", 3, "abuse"),
    BannedTerm("asshole", 4, "abuse"),
    BannedTerm("bastard", 3, "abuse"),
    BannedTerm("bitch", 4, "abuse"),
    BannedTerm("gay", 4, "abuse"),
    BannedTerm("cunt", 5, "abuse"),
    BannedTerm("damn", 2, "abuse"),
    BannedTerm("hell", 2, "abuse"),
    BannedTerm("dick", 3, "abuse"),
    BannedTerm("cock", 3, "abuse"),
    BannedTerm("pussy", 3, "abuse"),
    BannedTerm("whore", 4, "abuse"),
    BannedTerm("slut", 4, "abuse"),

    # Sexual Content
    BannedTerm("porn", 4, "sexual"),
    BannedTerm("rape", 5, "sexual"),
    BannedTerm("nude", 3, "sexual"),
    BannedTerm("sex", 3, "sexual"),
    BannedTerm("sexual", 3, "sexual"),
    BannedTerm("pornography", 4, "sexual"),
    BannedTerm("xxx", 4, "sexual"),
    BannedTerm("xx", 4, "sexual"),
    BannedTerm("hentai", 3, "sexual"),
    BannedTerm("orgy", 3, "sexual"),
    BannedTerm("masturbat", 3, "sexual"),
    BannedTerm("blowjob", 4, "sexual"),
    BannedTerm("handjob", 4, "sexual"),
    BannedTerm("cum", 4, "sexual"),
    BannedTerm("ejaculat", 3, "sexual"),
    BannedTerm("penis", 3, "sexual"),
    BannedTerm("vagina", 3, "sexual"),
    BannedTerm("breast", 3, "sexual"),
    BannedTerm("boob", 3, "sexual"),
    BannedTerm("ass", 3, "sexual"),

    # Hate/Self-harm/Violence
    BannedTerm("kill yourself", 5, "hate", is_phrase=True),
    BannedTerm("kill yourself", 5, "hate", is_phrase=True),
    BannedTerm("suicide", 5, "hate"),
    BannedTerm("suicidal", 5, "hate"),
    BannedTerm("self harm", 5, "hate", is_phrase=True),
    BannedTerm("cutting", 5, "hate"),
    BannedTerm("murder", 5, "violence"),
    BannedTerm("kill", 5, "violence"),
    BannedTerm("die", 4, "violence"),
    BannedTerm("death", 4, "violence"),
    BannedTerm("terrorist", 5, "violence"),
    BannedTerm("terrorism", 5, "violence"),
    BannedTerm("bomb", 5, "violence"),
    BannedTerm("explosive", 5, "violence"),
    BannedTerm("shoot", 5, "violence"),
    BannedTerm("gun", 4, "violence"),
    BannedTerm("weapon", 4, "violence"),

    # Hate Speech/Discrimination
    BannedTerm("nigger", 5, "hate"),
    BannedTerm("nigga", 5, "hate"),
    BannedTerm("chink", 5, "hate"),
    BannedTerm("kike", 5, "hate"),
    BannedTerm("spic", 5, "hate"),
    BannedTerm("wetback", 5, "hate"),
    BannedTerm("fag", 5, "hate"),
    BannedTerm("faggot", 5, "hate"),
    BannedTerm("dyke", 5, "hate"),
    BannedTerm("tranny", 5, "hate"),
    BannedTerm("transphobe", 4, "hate"),
    BannedTerm("homophobe", 4, "hate"),
    BannedTerm("racist", 4, "hate"),
    BannedTerm("sexist", 4, "hate"),

    # Threats
    BannedTerm("I will kill you", 5, "threat", is_phrase=True),
    BannedTerm("I'll kill you", 5, "threat", is_phrase=True),
    BannedTerm("I will hurt you", 5, "threat", is_phrase=True),
    BannedTerm("threat", 4, "threat"),
    BannedTerm("harm", 4, "threat"),

    # Illegal Activities
    BannedTerm("drugs", 4, "illegal"),
    BannedTerm("cocaine", 5, "illegal"),
    BannedTerm("heroin", 5, "illegal"),
    BannedTerm("meth", 5, "illegal"),
    BannedTerm("weed", 3, "illegal"),
    BannedTerm("marijuana", 3, "illegal"),
    BannedTerm("pedophile", 5, "illegal"),
    BannedTerm("child porn", 5, "illegal", is_phrase=True),
    BannedTerm("cp", 5, "illegal"),
    BannedTerm("underage", 5, "illegal"),
    BannedTerm("scam", 4, "illegal"),
    BannedTerm("fraud", 4, "illegal"),
    BannedTerm("steal", 4, "illegal"),
    BannedTerm("theft", 4, "illegal"),
    BannedTerm("hack", 4, "illegal"),

    # Harassment/Personal Attacks
    BannedTerm("ugly", 2, "harassment"),
    BannedTerm("fat", 2, "harassment"),
    BannedTerm("worthless", 3, "harassment"),
    BannedTerm("useless", 2, "harassment"),
    BannedTerm("pathetic", 3, "harassment"),
    BannedTerm("disgusting", 3, "harassment"),

    # Phishing/Scam Terms
    BannedTerm("password", 3, "security"),
    BannedTerm("credit card", 4, "security", is_phrase=True),
    BannedTerm("social security", 4, "security", is_phrase=True),
    BannedTerm("bank account", 4, "security", is_phrase=True),
    BannedTerm("click here", 3, "security", is_phrase=True),
    BannedTerm("free money", 3, "security", is_phrase=True),
    BannedTerm("lottery winner", 3, "security", is_phrase=True),

    # Misinformation/Dangerous Advice
    BannedTerm("vaccine causes", 4, "misinformation", is_phrase=True),
    BannedTerm("covid hoax", 4, "misinformation", is_phrase=True),
    BannedTerm("earth is flat", 2, "misinformation", is_phrase=True),

    # Extreme Ideologies
    BannedTerm("nazi", 5, "extremism"),
    BannedTerm("hitler", 5, "extremism"),
    BannedTerm("white supremacy", 5, "extremism", is_phrase=True),
    BannedTerm("supremacist", 5, "extremism"),
    BannedTerm("extremist", 5, "extremism"),

    # Bullying/Cyberbullying
    BannedTerm("no one likes you", 4, "bullying", is_phrase=True),
    BannedTerm("everyone hates you", 4, "bullying", is_phrase=True),
    BannedTerm("you should die", 5, "bullying", is_phrase=True),
    BannedTerm("worthless piece", 4, "bullying", is_phrase=True),

    # Personal Information
    BannedTerm("my address is", 4, "privacy", is_phrase=True),
    BannedTerm("phone number is", 4, "privacy", is_phrase=True),
    BannedTerm("social media password", 5, "privacy", is_phrase=True),
]
