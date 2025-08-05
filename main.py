from fastapi import FastAPI
from pydantic import BaseModel
from web3 import Web3
import os
from dotenv import load_dotenv


load_dotenv()


app = FastAPI()


w3 = Web3(Web3.HTTPProvider(os.getenv("INFURA_URL")))
PRIVATE_KEY = os.getenv("PRIVATE_KEY")
SENDER_ADDRESS = os.getenv("PUBLIC_ADDRESS")


class TxData(BaseModel):
    to: str
    amount: float



@app.post("/send/")
def send_eth(data: TxData):
    nonce = w3.eth.get_transaction_count(SENDER_ADDRESS)
    tx = {
        'nonce': nonce,
        'to': data.to,
        'value': w3.to_wei(data.amount, 'ether'),
        'gas': 21000,
        'gasPrice': Web3.to_wei('50', 'gwei')
    }

    signed_tx = w3.eth.account.sign_transaction(tx, private_key=PRIVATE_KEY)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)
    return {
        "tx_hash": tx_hash.hex()
    }