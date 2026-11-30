
import random
import time
import matplotlib.pyplot as plt

from dijkstra import dijkstra


def generate_test_graph(size):
    graph = {str(i): [] for i in range(size)}

    # Ensure all locations are connected
    for i in range(size - 1):
        weight = random.randint(1, 20)
        graph[str(i)].append((str(i + 1), weight))
        graph[str(i + 1)].append((str(i), weight))

    # Add extra roads
    for _ in range(size * 2):
        a = random.randint(0, size - 1)
        b = random.randint(0, size - 1)

        if a != b:
            weight = random.randint(1, 20)
            graph[str(a)].append((str(b), weight))
            graph[str(b)].append((str(a), weight))

    return graph


def run_benchmark():
    sizes = [50, 100, 200, 400]
    times = []

    for size in sizes:
        graph = generate_test_graph(size)

        start_time = time.perf_counter()
        dijkstra(graph, "0", str(size - 1))
        end_time = time.perf_counter()

        execution_time = end_time - start_time
        times.append(execution_time)

        print(
            "Locations:", size,
            "| Execution Time:", round(execution_time, 6), "seconds"
        )

    plt.plot(sizes, times, marker="o")
    plt.xlabel("Number of Locations")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Dijkstra Algorithm Performance")
    plt.grid(True)

    plt.savefig("output/performance_chart.png", dpi=300)
    plt.show()
    plt.close()

    print("Performance chart saved in output folder!")


if __name__ == "__main__":
    run_benchmark()
