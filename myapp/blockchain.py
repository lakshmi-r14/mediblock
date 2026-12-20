import json
import os
from web3 import Web3
from solcx import compile_source, install_solc

# Install compiler
install_solc("0.8.0")

# Connect to Ganache
ganache_url = "http://127.0.0.1:7545"
w3 = Web3(Web3.HTTPProvider(ganache_url))

if not w3.is_connected():
    print("❌ Ganache not connected")
    exit()
else:
    print("✅ Connected to Ganache")

w3.eth.default_account = w3.eth.accounts[0]

# File paths
# sol_path = r"C:\Users\lenovo\PycharmProjects\mediblock\myapp\contract\HealthRecords.sol"
# sol_path = r"C:\Users\user\Downloads\Telegram Desktop\mediblock -18226\mediblock\myapp\contract\Healthrecords.Sol"
sol_path = r"C:\Users\lenovo\Downloads\mediblock_2\mediblock\myapp\contract\Healthrecords.Sol"
# deploy_info_path = r"C:\Users\lenovo\PycharmProjects\mediblock\myapp\contract\deployed.json"
# deploy_info_path = r"C:\Users\user\Downloads\Telegram Desktop\mediblock -18226\mediblock\myapp\contract\deployed.json"
deploy_info_path = r"C:\Users\lenovo\Downloads\mediblock_2\mediblock\myapp\contract\deployed.json"

# Read contract
with open(sol_path, "r", encoding="utf-8") as file:
    contract_source = file.read()

# Compile
compiled_sol = compile_source(contract_source, solc_version="0.8.0")

# Make sure contract name matches Solidity file
contract_interface = compiled_sol['<stdin>:HealthInsurance']

# Check if already deployed
if os.path.exists(deploy_info_path):

    with open(deploy_info_path, "r") as f:
        deploy_data = json.load(f)

    contract_address = deploy_data["address"]
    abi = deploy_data["abi"]

    contract = w3.eth.contract(address=contract_address, abi=abi)
    print("✔ Contract loaded from existing deployment:", contract_address)

else:
    # Deploy
    StudentContract = w3.eth.contract(
        abi=contract_interface['abi'],
        bytecode=contract_interface['bin']
    )

    tx_hash = StudentContract.constructor().transact()
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

    contract_address = tx_receipt.contractAddress
    abi = contract_interface["abi"]

    with open(deploy_info_path, "w") as f:
        json.dump({"address": contract_address, "abi": abi}, f)

    contract = w3.eth.contract(address=contract_address, abi=abi)
    print("✅ Contract deployed and saved:", contract_address)
