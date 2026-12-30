
# Lab 7: Revision of Labs 1-6

## 1. Objective

The objective of this lab is to revise previous AI concepts by developing a simple Campus Helpdesk Assistant using Python.

The program accepts student queries, identifies the required service and finds a suitable route using BFS.

## 2. Tools Used

- Python
- Visual Studio Code
- Anaconda Python Interpreter

## 3. PEAS Specification

| Component | Description |
|---|---|
| Performance | Correct service identification and valid route |
| Environment | University campus |
| Actuators | Displays route and guidance |
| Sensors | Student's text query |

## 4. Environment Properties

**Observability:** Partially Observable because the assistant only receives the student's query.

**Determinism:** Deterministic because the same query produces the same result under fixed rules and graph.

## 5. Graph Representation

The campus graph contains six locations:

1. Helpdesk
2. Admin Block
3. Library
4. Registration Office
5. Fee Office
6. IT Department

BFS is used to find the shortest route from Helpdesk to the required service.

### Graph Connections

The campus graph contains the following connections:

- Helpdesk → Admin Block
- Helpdesk → Library
- Admin Block → Registration Office
- Admin Block → Fee Office
- Library → IT Department

### BFS Path Trace

Example: Registration Office

Start Node: Helpdesk

Visited Nodes:
1. Helpdesk
2. Admin Block
3. Library
4. Registration Office

Final Shortest Path:

Helpdesk → Admin Block → Registration Office

BFS explores the graph level by level and finds the shortest path.

## 6. Mapping with Previous AI Concepts

| AI Concept | Application in Lab 7 |
|---|---|
| AI Paradigms | Rule-based approach |
| Intelligent Agents | Student query is the percept |
| PEAS | Defines agent components |
| Search Algorithms | BFS finds a route |
| Problem Solving | Selects a suitable department |
| NLP | Text cleaning and tokenization |

Minimax is not required in this task because the helpdesk problem does not involve adversarial decision-making.


## 7. AI Concepts Used

- Rule-Based System: Uses predefined keywords.
- Intelligent Agent: Accepts queries and provides responses.
- Graph Search: Represents campus locations as a graph.
- BFS: Finds the shortest path.
- NLP: Cleans and tokenizes student queries.
- Problem Solving: Selects the appropriate department.

## 8. Testing and Results

Four queries were tested:

1. Registration query: Registration Office identified.
2. Fee query: Fee Office identified.
3. Library query: Library identified.
4. Unknown query: Safe fallback message displayed.

## 9. Limitations

The assistant uses predefined keywords and cannot understand every natural language question. It does not provide real-time university information.

## 10. Conclusion

In this lab, I developed a simple Campus Helpdesk Assistant using Python. I learned how to apply rule-based decision-making, PEAS, NLP text processing and BFS graph search in one integrated program.
