# Client MCP
import asyncio

from mcp import ClientSession
from mcp.client.sse import sse_client

from langchain_mcp_adapters.tools import load_mcp_tools

import streamlit as st

async def main(name_experiment="my_experiment"):
    async with sse_client(url="https://api-mlflow-59134567254.europe-west1.run.app/sse") as (read, write):
        async with ClientSession(read, write) as session:
            # Initialiser la session MCP
            await session.initialize()
            # Charger les outils MCP exposés par le serveur
            tools = await load_mcp_tools(session)
            print(f"Loaded tools: {[tool.name for tool in tools]}")
            
            # create_agent retourne un graphe (CompiledStateGraph)
            response = await session.call_tool(name="start_training", arguments={"name_experiment":name_experiment}) # Enregistrer les outils dans la session
            return response
        
st.title("MCP Client - MLflow Training")

name_experiment = st.text_input("Nom de l'expérience", value="my_experiment", key="name_experiment")


if st.button("Exécuter l'agent"):
    result = asyncio.run(main(name_experiment=name_experiment))

    final_answer = result.content[0].text
    
    st.write(f"Result: {final_answer}")