# Neuroevolution with NEAT in Gymnasium Environments

This repository contains experiments with the NEAT algorithm
(NeuroEvolution of Augmenting Topologies) applied to selected control
environments from the Gymnasium library.

The goal of the project is to evolve neural network controllers capable of
solving reinforcement learning tasks without using gradient-based training.

## Environments

The repository currently contains experiments for:

| Environment | Objective |
|---|---|
| CartPole | Balance a pole mounted on a moving cart |
| Acrobot | Swing a two-link robotic system above the required height |
| Pendulum-v1 | Control and stabilize an inverted pendulum |

## Repository structure

```text
golem_projekt_wstepny_t9/
│
├── cartpole/
│   ├── train.py
│   ├── config-neat.txt
│   ├── create_gif.py
│   ├── draw_neat_graph.py
│   ├── visualize.py
│   └── cartpole.gif
│
├── acrobot/
│   ├── neat-python api version/
│   ├── md files/
│   └── requirements.txt
│
└── Pendulum_v1/
    ├── training.py
    ├── test.py
    ├── visualize.py
    ├── config
    ├── requirements.txt
    └── pendulum_result.gif
