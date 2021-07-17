"""Helpers to seed new ZeroDayNotebook entries."""

import random
from typing import Dict, List

_STAIRS: List[str] = [
    "research", "prototype", "writeup", "audit", "script"  # random vibes
]

_WEB2_DOMAINS: List[str] = [
    "payment pipeline", "live collaboration", "legacy API", "data export", "ops dashboard"
]

_WEB3_DOMAINS: List[str] = [
    "smart contract wallet", "staking market", "zk tooling", "cross-chain relay", "onchain data vault"
]

_TOOLS: List[str] = [
    "Flask", "FastAPI", "Rust", "Python", "Go", "Solidity", "Hardhat", "PyTorch", "NumPy"
]

_TAGS: List[str] = [
    "brainstorm", "security", "automation", "analytics", "bot", "botnet", "ai", "data", "research"
]


def _pick_domain(web3_bias: bool) -> str:
    pool = _WEB3_DOMAINS if web3_bias else _WEB2_DOMAINS
    return random.choice(pool)


def _pick_stack() -> str:
    return random.choice(_TOOLS)


def seed_note(web3_bias: bool = False) -> Dict[str, str]:
    stage = random.choice(_STAIRS)
    domain = _pick_domain(web3_bias)
    stack = _pick_stack()
    title = f"{stage.title()} {domain} with {stack}"
    body = (
        f"Spotted a ridge in {domain}. Need to sketch how {stack} could make that repeatable. "
        f"Focus on {stage} plus a quick audit of the surrounding assumptions."
    )
    tags = random.sample(_TAGS, 3)
    return {
        "title": title,
        "body": body,
        "tags": tags,
        "stack": stack,
    }


def balanced_seed() -> Dict[str, str]:
    bias = random.choice([True, False])
    return seed_note(web3_bias=bias)
