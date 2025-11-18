from web3 import Web3
from typing import Dict, Optional
import time
from datetime import datetime
import sys
import os

# import config

class ChainlinkCollector:

    def __init__(self, rpc_endpoint: str = RPC_ENDPOINT #need to define in config
                 ):
        self.w3 = Web3(Web3.HTTPProvider(rpc_endpoint))
        if not self.w3.is_connected():
            raise ConnectionError(f"Failed to connect {rpc_endpoint}")
        
        self.feeds = {}

        # for asset_name, 

    def get_price(self, asset: str):
        if asset not in self.feeds:
            print(f"Asset not in available feeds. Please try again")
            return None