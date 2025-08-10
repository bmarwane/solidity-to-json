# Introduction

simple script to recursively parse all solidity files in a folder to save its definition in json format.

# Installation

```sh
pip install -r requirements.txt
```

# usage

```sh
python3 src/main.py <path to contracts root folder> <contracts folder name>
```

generated files would be in the `output` folder.

example:

```sh
python3 src/main.py /myprojects/blockchain/T-REX/contracts/ /T-REX
```
