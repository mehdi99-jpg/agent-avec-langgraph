# TP Agent avec LangGraph
**Auteur : HYNDI ELMEHDI**

Ce projet implémente un agent conversationnel avancé utilisant LangGraph et un LLM local (Ollama). Il couvre l'utilisation d'outils (tools), les workflows fonctionnels et le mécanisme de validation humaine (Human-In-The-Loop).

## Prerequisites

1. Ollama installé et en cours d'exécution.
2. Modèle Llama 3.2 3b téléchargé :
   ```bash
   ollama pull llama3.2:3b
   ```
3. Bibliothèques Python installées :
   ```bash
   pip install langchain-ollama langgraph python-dotenv
   ```

## Comment executer le projet

Le projet est divisé en plusieurs scripts correspondant aux étapes du TP :

### 1. Configuration des Outils (tools_setup.py)
Ce fichier définit les fonctions arithmétiques (add, multiply, divide) que l'agent peut utiliser.

### 2. Agent avec Noeuds et Streaming (agent_node.py)
Démontre la structure de base d'un graphe d'agent et le streaming des messages.
```bash
python agent_node.py
```
**Preuves d'execution :**
![Agent Node Part 1](snapshots/node-agent-part1.png)
![Agent Node Part 2](snapshots/node-agent-part2.png)

### 3. Workflow HITL Fonctionnel (workflow_hitl.py)
Démontre l'utilisation de @task et @entrypoint avec une interruption pour validation.
```bash
python workflow_hitl.py
```
**Preuve d'execution :**
![Workflow HITL](snapshots/workflow-hitl.png)

### 4. Agent Avance avec Validation (TP Final) (advanced_agent.py)
Le script principal combinant les outils, la pause pour approbation humaine, la gestion des checkpoints et le "forking" d'état.
```bash
python advanced_agent.py
```
**Preuve d'execution :**
![Advanced Agent](snapshots/advenced-agent.png)

## Workflow du Projet

Le workflow suit la logique LangGraph suivante :

1. START : L'utilisateur envoie une requête (ex: "Additionne 3 et 4").
2. llm_call : Le LLM (Llama 3.2) analyse la requête et décide s'il doit utiliser un outil.
3. should_continue : 
   - Si un outil est requis -> Vers le noeud approve.
   - Si la réponse est prête -> Vers END.
4. approve : Le système s'arrête (interrupt) et attend une validation humaine.
5. tool_node : Si approuvé, l'outil est exécuté et le résultat est renvoyé au LLM.
6. Persistence : Grâce à InMemorySaver, l'historique complet est sauvegardé, permettant de reprendre une exécution ou de modifier le passé (fork).

---
