import neat
import gymnasium as gym
import numpy as np
import pickle
from typing import List, Tuple, Any
from graph_visual import draw_net

# Typy pomocnicze
GenomeList = List[Tuple[int, neat.DefaultGenome]]


def eval_genomes(genomes: GenomeList, config: neat.Config) -> None:
    env: gym.Env = gym.make("Acrobot-v1")

    for genome_id, genome in genomes:
        net: neat.nn.FeedForwardNetwork = neat.nn.FeedForwardNetwork.create(genome, config)

        observation: np.ndarray
        info: dict
        observation, info = env.reset()

        genome.fitness = 0.0
        done: bool = False
        truncated: bool = False

        while not (done or truncated):
            output: List[float] = net.activate(observation)

            action: int = np.argmax(output)

            observation, reward, done, truncated, info = env.step(action)

            genome.fitness += float(reward)

    env.close()


def run(config_path: str) -> Tuple[neat.DefaultGenome, neat.Config]:
    config: neat.Config = neat.Config(neat.DefaultGenome, neat.DefaultReproduction,
                                      neat.DefaultSpeciesSet, neat.DefaultStagnation,
                                      config_path)

    p: neat.Population = neat.Population(config)

    p.add_reporter(neat.StdOutReporter(True))
    stats: neat.StatisticsReporter = neat.StatisticsReporter()
    p.add_reporter(stats)

    winner: neat.DefaultGenome = p.run(eval_genomes, 300)

    print('\nNajlepszy genom:\n{!s}'.format(winner))
    print("\n--- Szczegóły węzłów zwycięskiego genomu ---")

    for node_id, node_data in winner.nodes.items():
        print(f"Węzeł {node_id}: funkcja aktywacji = {node_data.activation}")

    with open("winner-acrobot.pkl", "wb") as f:
        pickle.dump(winner, f)

    return winner, config


def replay_genome(genome: neat.DefaultGenome, config: neat.Config) -> None:
    env: gym.Env = gym.make("Acrobot-v1", render_mode="human")
    net: neat.nn.FeedForwardNetwork = neat.nn.FeedForwardNetwork.create(genome, config)

    observation: np.ndarray
    info: dict
    observation, info = env.reset()

    done: bool = False
    truncated: bool = False

    print("Odtwarzanie najlepszego modelu...")
    while not (done or truncated):
        output: List[float] = net.activate(observation)
        action: int = np.argmax(output)
        observation, reward, done, truncated, info = env.step(action)

    env.close()


if __name__ == "__main__":
    winner: neat.DefaultGenome
    config: neat.Config

    winner, config = run(config_path='config-acrobot')

    draw_net(config, winner, filename="winner_graph.gv")

    replay_genome(winner, config)