import os
import matplotlib.pyplot as plt
import io
from src.port.Igraphic import grafic

class Graphic(grafic):
 def plot_graph(self, value, dates, color: str = None):
    buffer = io.BytesIO()
   
    plt.figure(figsize=(8, 4))
    plt.plot(dates, value, marker="o", color=color)
    plt.xlabel("Data")
    plt.ylabel("Pontos")
    plt.title("Contribuição ao longo do tempo")
    plt.grid(True)
    
    plt.savefig(buffer, format="png", bbox_inches="tight")
    plt.close()

    buffer.seek(0)
    return buffer

