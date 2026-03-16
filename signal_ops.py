import matplotlib.pyplot as plt



def signal_min(values):
    return min(values)


def signal_max(values):
    return max(values)


def signal_avg(values):
    return sum(values) / len(values)


def load_signal_from_txt(path):
    signal = []
    with open(path, "r") as file:
        for line in file:
            signal.append(float(line))

    return signal

def plot_signal(values):
    plt.plot(values)
    plt.show()

if __name__ == "__main__":

    demo_values = load_signal_from_txt('ekg_signal.txt')
    print("signal_min:", signal_min(demo_values))
    print("signal_max:", signal_max(demo_values))
    print("signal_avg:", round(signal_avg(demo_values), 2))
    plot_signal(demo_values)

