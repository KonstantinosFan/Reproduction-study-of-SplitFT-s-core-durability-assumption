# Reproduction-study-of-SplitFT-s-core-durability-assumption
Reproduction study of SplitFT (EuroSys 2024): testing the core WAL write size assumption across value sizes using SQLite and Python


# SplitFT Reproduction Study

Reproduction study of the core durability assumption in:

> Xuhao Luo, Ramnatthan Alagappan, and Aishwarya Ganesan.
> SplitFT: Fault Tolerance for Disaggregated Datacenters 
> via Remote Memory Logging. EuroSys 2024.
> https://doi.org/10.1145/3627703.3629561

## What This Reproduces

SplitFT's design assumes WAL writes in storage applications 
are consistently small. The original paper validates this 
only for 24-byte keys and 100-byte values. This study 
extends the evaluation to value sizes from 100B to 100KB 
to test whether this assumption holds.

## Requirements

- Python 3
- matplotlib
- numpy
- SQLite (built into Python)

## Setup

pip3 install matplotlib numpy

## Results

The strong vs weak throughput gap drops from 73.8x at 100B 
to 3.8x at 100KB, showing that SplitFT's performance 
motivation weakens significantly for large-value workloads.

## Note on the Official Artifact

The YCSB-cpp benchmark provided by the authors at
github.com/dassl-uiuc/YCSB-cpp could not be compiled 
without the full NCL infrastructure due to an undisclosed 
dependency on the eRPC library, which requires physical 
RDMA hardware. This Python implementation serves as an 
equivalent standalone alternative.

## About

This repository contains the artifact for a reproduction 
project completed as part of CS590.45: Modern Topics on 
Scalable Storage Systems.
