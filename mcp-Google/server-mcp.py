# Server MCP
from fastmcp import FastMCP
import mlflow
import os

mcp = FastMCP("MonServeurExpert")

@mcp.tool()
def start_training(name_experiment:str) -> str:
    """Fonction pour démarrer l'entraînement d'un modèle avec MLflow.

    Args:
        name_experiment (str): Nom de l'expérience MLflow.

    Returns:
        str: Message de succès.
    """

    mlflow.set_tracking_uri("https://orange-fiesta-p9qwpr7pvqrc7xxv-5000.app.github.dev/")
    mlflow.set_experiment(name_experiment)
    with mlflow.start_run():
        mlflow.log_param("param1", "value1")
        mlflow.log_metric("metric1", 0.9)

    return f"L'expérience MLflow : {name_experiment} a été créée avec succès !"


if __name__ == "__main__":
    mcp.run("sse", host="0.0.0.0",  port=os.environ.get("PORT", 8000))