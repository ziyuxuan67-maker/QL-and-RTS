Discovery of intervention targets in complex gene regulatory networks

Overview:
This project provides a data-driven computational framework to identify intervention targets in complex gene regulatory networks (GRNs). This method combines model-free Reinforcement Learning with an Individual-based Mean-Field (IBMF) approximation technique. This approach enables efficient policy search within high-dimensional Boolean gene regulatory networks without the need to completely reconstruct the network's topological structure. 

To eliminate redundant targets introduced by the mean-field approximation, this framework introduces a Reverse Test Set (RTS) validation procedure. This procedure systematically evaluates the necessity of each candidate intervention through targeted in silico perturbations.

Included Files:
`17nodeQL.py`: Q-learning algorithm implementation for the 17-node Drosophila segment polarity network. This script aims to find an intervention strategy that steers the network toward the wild-type attractor.
`29nodeQL.py`: Q-learning algorithm implementation for the 29-node T-cell large granular lymphocyte (T-LGL) leukemia survival network. The goal of this script is to discover intervention targets that drive the cells toward an apoptotic state.
`44nodeQL.py`: Q-learning algorithm implementation for the 44-node guard cell abscisic acid (ABA) signaling network. This script aims to find control nodes that prompt the system to reach the stomatal closure state.
`RTS(example-44).py`: Example code for the Reverse Test Set (RTS) validation procedure, using the 44-node ABA signaling network as an example. RTS determines the necessity of an intervention target and removes redundant targets by evaluating whether the system can still reach the target state after removing a specific target.

Key Results:
The minimal intervention target sets discovered in the aforementioned benchmark networks using this framework are as follows:
17-node network: Discovered an intervention target set containing SLP, nWG, and nHH.
29-node network: Discovered an intervention target set containing IL15, PDGF, and S1P.
44-node network: Discovered an intervention target set containing ERA1, ABH1, GCR1, ABA, AGB1, and Ca2.c.

Dependencies:
Running this code requires the following Python libraries:
`numpy`
`pandas`
`matplotlib`

Usage:
1. Run the corresponding Q-learning script (e.g., `python 44nodeQL.py`) to obtain a candidate set of intervention targets through reinforcement learning. The program will output charts of the convergence process and the final Q-table.
2. After obtaining the candidate intervention set, run the RTS validation script (e.g., `python RTS(example-44).py`) for subsequent screening. This step will eliminate redundant nodes caused by the mean-field approximation and output the final validated minimal intervention set.
